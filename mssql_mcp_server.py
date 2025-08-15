import pyodbc
from mcp.server.fastmcp import FastMCP
from mcp.types import Tool

# Initialize MCP server
mcp = FastMCP("MSSQL MCP Server", instructions="Query local SQL Server Express via MCP")

# SQL Server connection string (Windows Authentication)
CONN_STR = (
    "DRIVER={ODBC Driver 20 for SQL Server};"
    "SERVER=LAPTOP-5F41ORE4\\SQLEXPRESS;"
    "Trusted_Connection=yes;"
)

# Function to run SQL queries
def run_query(sql: str):
    try:
        with pyodbc.connect(CONN_STR) as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            
            # If it's a SELECT, fetch results
            if sql.strip().lower().startswith("select"):
                columns = [column[0] for column in cursor.description]
                rows = cursor.fetchall()
                return [dict(zip(columns, row)) for row in rows]
            else:
                conn.commit()
                return {"status": "Query executed successfully"}
    except Exception as e:
        return {"error": str(e)}

# Register MCP Tool
@mcp.tool()
def query_mssql(sql: str):
    """
    Run a SQL query against local SQL Server Express.
    - sql: SQL query to execute.
    """
    return run_query(sql)

# Start MCP server
if __name__ == "__main__":
    mcp.run()
