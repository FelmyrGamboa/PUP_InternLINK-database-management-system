# PUP_InternLINK-database-management-system SETUP NOTES

## Dependencies needed

- Python
- MySQL
- MySQL Workbench
- HeidiSQL _(optional for easier database management)_

## How to setup the environment

- Create a virtual environment
  `python -m venv .venv`

- Enter the virtual environment created

* For Windows
  `.venv\Script\activate`
* For Linux
  `source .venv\bin\activate`

- Install all needed libraries or packages for the code using the provided requirements.txt
  `pip install -r requirements.txt`

- Run the python file to test things

## How to setup the mysql database provided

- Use the sql script provided to upload the complete database tables (_updated_pup_ilink_db.sql_)

## Folder Structure

- `models`
  - **actual database** structure that represents all the entities in the system using SQLAlchemy ORM
- `schemas`
  - **data validation and serialization** which controls the structur of data before entering and leaving the API that uses pydantic for safer database queries like insertions and updates.
- `crud`
  - **database operations** that is responsible for interacting with the database which mainly handles all creation, modification, retrievals and even removal of records using SQlAlchemy
- `routers`
  - **API Endpoints and request handling**that are received using HTTP requests, validate data using schemas and call the needed CRUD function to return a response. A layer which connects the endpoints to the business logic and operations.
