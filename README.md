# PUP_InternLINK-database-management-system SETUP NOTES

## Dependencies needed 
- Python 
- MySQL
- MySQL Workbench 
- HeidiSQL *(optional for easier database management)*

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

- Use the sql script provided to upload the complete database tables (_pup_ilink_db_completed_table_ver1.sql_)
