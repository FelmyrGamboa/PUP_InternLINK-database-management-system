"""Interactive CRUD console for the tables in the InternLINK database."""

from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from sqlalchemy import Date, DateTime, Enum, ForeignKey, Integer, Numeric, String, select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from database import Base, session_local
from models import (
    Applications,
    Colleges,
    Companies,
    CompanySupervisors,
    Departments,
    Evaluations,
    Faculties,
    InternshipOpportunities,
    InternshipPlacements,
    Programs,
    ProgressReport,
    Requirements,
    StudentSubmissons,
    Students,
    Users,
)


TABLES = [
    Colleges,
    Departments,
    Programs,
    Users,
    Students,
    Faculties,
    Companies,
    CompanySupervisors,
    InternshipOpportunities,
    Applications,
    InternshipPlacements,
    Evaluations,
    ProgressReport,
    Requirements,
    StudentSubmissons,
]

# Password hashes are writeable for account CRUD, but should not be printed in
# the console's list and selection views.
SENSITIVE_COLUMNS = {"password_hash"}


def primary_key_column(model):
    keys = model.__mapper__.primary_key
    if len(keys) != 1:
        raise ValueError(f"{model.__name__} must have exactly one primary key column")
    return keys[0]


def referenced_model(column):
    foreign_key = next(iter(column.foreign_keys), None)
    if foreign_key is None:
        return None
    target_table = foreign_key.column.table
    return next(
        (mapper.class_ for mapper in Base.registry.mappers if mapper.local_table is target_table),
        None,
    )


def display_value(value):
    if value is None:
        return "NULL"
    if isinstance(value, (date, datetime)):
        return value.isoformat(sep=" ") if isinstance(value, datetime) else value.isoformat()
    return str(value)


def record_summary(record):
    parts = []
    for column in record.__table__.columns:
        if column.name in SENSITIVE_COLUMNS:
            value = "[hidden]"
        else:
            value = display_value(getattr(record, column.name))
        parts.append(f"{column.name}={value}")
    return ", ".join(parts)


def list_records(session, model):
    key = primary_key_column(model)
    records = session.scalars(select(model).order_by(key)).all()
    if not records:
        print("No records found.")
        return []

    print(f"\n{model.__tablename__} records")
    for index, record in enumerate(records, start=1):
        print(f"{index}. {record_summary(record)}")
    return records


def choose_record(session, model, prompt):
    records = list_records(session, model)
    if not records:
        return None

    while True:
        choice = input(f"{prompt} (number, or 0 to go back): ").strip()
        if choice == "0":
            return None
        if choice.isdigit() and 1 <= int(choice) <= len(records):
            return records[int(choice) - 1]
        print("Choose a number from the list, or 0 to go back.")


def choose_foreign_key(session, column, current=None):
    target_model = referenced_model(column)
    if target_model is None:
        raise ValueError(f"Could not resolve referenced table for {column.name}")

    target_key = primary_key_column(target_model)
    records = session.scalars(select(target_model).order_by(target_key)).all()
    print(f"Available {target_model.__tablename__} records for {column.name}:")
    for index, record in enumerate(records, start=1):
        print(f"  {index}. {record_summary(record)}")
    if not records:
        print("  No referenced records exist yet. Create one first.")
        return None

    while True:
        prompt = f"Select {column.name} by number"
        if current is not None:
            prompt += f" (current: {current}; Enter keeps it)"
        choice = input(f"{prompt}, or 0 to cancel: ").strip()
        if not choice and current is not None:
            return current
        if choice == "0":
            return None
        if choice.isdigit() and 1 <= int(choice) <= len(records):
            return getattr(records[int(choice) - 1], target_key.key)
        print("Choose a number from the list, or 0 to cancel.")


def parse_value(column, raw_value):
    sql_type = column.type
    if isinstance(sql_type, Enum):
        if raw_value not in sql_type.enums:
            raise ValueError(f"Choose one of: {', '.join(sql_type.enums)}")
        return raw_value
    if isinstance(sql_type, DateTime):
        try:
            return datetime.fromisoformat(raw_value)
        except ValueError as error:
            raise ValueError("Use date and time format YYYY-MM-DD HH:MM:SS") from error
    if isinstance(sql_type, Date):
        try:
            return date.fromisoformat(raw_value)
        except ValueError as error:
            raise ValueError("Use date format YYYY-MM-DD") from error
    if isinstance(sql_type, Integer):
        try:
            return int(raw_value)
        except ValueError as error:
            raise ValueError("Enter a whole number") from error
    if isinstance(sql_type, Numeric):
        try:
            return Decimal(raw_value)
        except InvalidOperation as error:
            raise ValueError("Enter a valid number") from error
    if isinstance(sql_type, String):
        return raw_value
    if getattr(sql_type, "python_type", None) is bool:
        normalized = raw_value.lower()
        if normalized in {"1", "true", "yes", "y"}:
            return True
        if normalized in {"0", "false", "no", "n"}:
            return False
        raise ValueError("Enter yes/no or true/false")
    return raw_value


def should_generate_primary_key(column):
    return column.primary_key and isinstance(column.type, Integer) and column.autoincrement is not False


def prompt_column_value(session, column, *, creating, current=None):
    label = f"{column.name} ({column.type})"
    if isinstance(column.type, Enum):
        label += f" [{'/'.join(column.type.enums)}]"

    if column.foreign_keys:
        return choose_foreign_key(session, column, current=current)

    while True:
        if not creating:
            suffix = f" [{display_value(current)}]"
        elif column.server_default is not None or column.default is not None:
            suffix = " [leave empty for default]"
        elif column.nullable:
            suffix = " [optional]"
        else:
            suffix = ""
        raw_value = input(f"{label}{suffix}: ").strip()

        if not creating and not raw_value:
            return current
        if creating and not raw_value:
            if column.server_default is not None or column.default is not None:
                return _OMIT
            if column.nullable:
                return None
            print("This field is required.")
            continue

        try:
            value = parse_value(column, raw_value)
            if value is None and not column.nullable:
                raise ValueError("This field cannot be NULL")
            return value
        except ValueError as error:
            print(error)


_OMIT = object()


def create_record(session, model):
    values = {}
    for column in model.__table__.columns:
        if should_generate_primary_key(column):
            continue
        value = prompt_column_value(session, column, creating=True)
        if value is None and column.foreign_keys:
            return None
        if value is not _OMIT:
            values[column.name] = value

    record = model.create(session, **values)
    print(f"Created: {record_summary(record)}")
    return record


def update_record(session, model):
    record = choose_record(session, model, "Select a record to update")
    if record is None:
        return

    changes = {}
    print("Press Enter to keep each current value.")
    for column in model.__table__.columns:
        value = prompt_column_value(
            session,
            column,
            creating=False,
            current=getattr(record, column.name),
        )
        if value != getattr(record, column.name):
            changes[column.name] = value

    if not changes:
        print("No changes made.")
        return

    record.update(session, **changes)
    print(f"Updated: {record_summary(record)}")


def delete_record(session, model):
    record = choose_record(session, model, "Select a record to delete")
    if record is None:
        return

    print(f"Selected: {record_summary(record)}")
    if input("Delete this record? [y/N]: ").strip().lower() != "y":
        print("Delete cancelled.")
        return

    record.delete(session)
    print("Record deleted.")


def run_operation(model, operation):
    try:
        with session_local() as session:
            if operation == "list":
                list_records(session, model)
            elif operation == "create":
                create_record(session, model)
            elif operation == "update":
                update_record(session, model)
            elif operation == "delete":
                delete_record(session, model)
    except IntegrityError as error:
        print("Database constraint rejected the change. Check required references, unique values, and check constraints.")
        print(f"Details: {error.orig}")
    except (SQLAlchemyError, ValueError) as error:
        print(f"Operation failed: {error}")


def table_menu(model):
    while True:
        print(f"\n===== CRUD: {model.__tablename__} =====")
        print("1. List records")
        print("2. Create record")
        print("3. Update record")
        print("4. Delete record")
        print("0. Back")
        choice = input("> ").strip()

        if choice == "0":
            return
        operations = {"1": "list", "2": "create", "3": "update", "4": "delete"}
        if choice in operations:
            run_operation(model, operations[choice])
        else:
            print("Choose 0, 1, 2, 3, or 4.")


def main():
    while True:
        print("\n====== PUP InternLINK CRUD ======")
        for index, model in enumerate(TABLES, start=1):
            print(f"{index}. {model.__tablename__}")
        print("0. Exit")

        choice = input("> ").strip()
        if choice == "0":
            print("Goodbye.")
            return
        if choice.isdigit() and 1 <= int(choice) <= len(TABLES):
            table_menu(TABLES[int(choice) - 1])
        else:
            print(f"Choose a number from 1 to {len(TABLES)}, or 0 to exit.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nCRUD console closed.")
