from langchain_community.utilities import SQLDatabase

def get_sql_connector(db_path: str) -> SQLDatabase:
    return SQLDatabase.from_uri(f"sqlite:///{db_path}")
