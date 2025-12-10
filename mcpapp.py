"""
IIS MCP Server

This module exposes a set of MCP tools that allow agents to query
employee data, passport information, visa information and travel information stored in
in-memory tables.

Transport: stdio
Framework: mcp.server.fastmcp
"""

#import asyncio
from typing import List

from mcp.server.fastmcp import FastMCP
from DemoData import EMPLOYEE_TABLE, PASSPORT_TABLE, VISA_TABLE, TRAVEL_TABLE

# Initialize MCP server
mcp = FastMCP("Travel-Tools")
#mcp_app = mcp.streamable_http_app()

@mcp.tool("get_employee_info")
async def get_employee_info(employee_id: str) -> str:
    """
        Retrieve detailed information about an employee using their unique ID.

        Args:
            employee_id (str): The unique identifier of the employee.

        Returns:
            str: A string representation of the employee information if found,
                 otherwise "Employee not found".
        """
    employee_info = EMPLOYEE_TABLE.get(employee_id)

    if not employee_info:
        return "Employee not found"

    return str(employee_info)

@mcp.tool("get_visa_ids_by_passport")
async def get_visa_ids_by_passport(passport_id: str) -> List[str]:
    """
        Retrieve visa ids using the unique passport ID.

        Args:
            passport_id (str): The unique identifier of the passport of an employee.

        Returns:
            List[str]: A list of visa IDs that match the passport ID provided as input.
                       Returns an empty list if no match is found.
    """
    passport_info = PASSPORT_TABLE.get(passport_id)

    if not passport_info:
        return list()

    return passport_info['visa-id']

@mcp.tool("get_travel_ids_by_passport")
async def get_travel_ids_by_passport(passport_id: str) -> List[str]:
    """
        Retrieve travel ids using the unique passport ID.

        Args:
            passport_id (str): The unique identifier of the passport of an employee.

        Returns:
            List[str]: A list of travel IDs that match the passport ID provided as input.
                       Returns an empty list if no match is found.
        """
    passport_info = PASSPORT_TABLE.get(passport_id)

    if not passport_info:
        return list()

    return passport_info['travel-id']

@mcp.tool("get_passport_details_from_employee_id")
async def get_passport_details_from_employee_id(employee_id: str) -> str:
    """
    Retrieve passport details for an employee using their employee ID.

    Args:
        employee_id (str): The unique identifier of the employee.

    Returns:
        str: A formatted, multi-line summary of the passport details including:
             - Employee ID
             - Employee Name
             - Passport ID
             - Passport Expiration Date
             - Visas
             - Travel ID

             If no data is found, returns a descriptive error message.
    """
    employee_info = EMPLOYEE_TABLE.get(employee_id)
    if not employee_info:
        return "Employee not found. Please check the employee ID."

    passport_info = PASSPORT_TABLE.get(employee_info["passport-id"])
    if not passport_info:
        return f"Passport details are not available for employee id {employee_id}."

    return (
        f"Employee ID: {employee_id}\n"
        f"Employee Name: {employee_info['name']}\n"
        f"Passport ID: {employee_info['passport-id']}\n"
        f"Passport Expiration Date: {passport_info['valid-till']}\n"
        f"Visas: {passport_info['visa-id']}\n"
        f"Travel ID: {passport_info['travel-id']}\n"
    )

@mcp.tool("get_passport_details_from_passport_id")
async def get_passport_details_from_passport_id(passport_id: str) -> str:
    """
    Retrieve passport details for an employee using the passport ID.

    Args:
        passport_id (str): The unique identifier of the passport document.

    Returns:
        str: A formatted, multi-line summary of the passport details including:
             - Employee ID
             - Passport ID
             - Passport Expiration Date
             - Visa IDs

             If no data is found, returns a descriptive error message.
    """
    passport_info = PASSPORT_TABLE.get(passport_id)
    if not passport_info:
        return f"Passport details are not available with passport id {passport_id}."

    return (
        f"Employee ID: {passport_info['employee_id']}\n"
        f"Passport ID: {passport_id}\n"
        f"Passport Expiration Date: {passport_info['valid-till']}\n"
        f"Visa ID: {passport_info['visa-id']}\n"
    )


@mcp.tool("get_visa_details")
async def get_visa_details(visa_id: str) -> str:
    """
    Retrieve visa details for an employee.

    Args:
        visa_id (str): The unique identifier of the visa document.

    Returns:
        str: A formatted, multi-line summary of the passport details including:
             - Employee ID
             - Passport ID
             - Visa Expiration Date
             - Visa Issued Country

             If no data is found, returns a descriptive error message.
    """
    visa_info = VISA_TABLE.get(visa_id)
    if not visa_info:
        return f"Visa details are not available for the id {visa_id}."

    return (
        f"Employee ID: {visa_info['employee_id']}\n"
        f"Passport ID: {visa_info['passport-id']}\n"
        f"Visa Expiration Date: {visa_info['valid-till']}\n"
        f"Visa Issued Country: {visa_info['country']}\n"
    )

@mcp.tool("get_travel_details")
async def get_travel_details(travel_id: str) -> str:
    """
    Retrieve travel details for an employee using the travel ID.

    Args:
        travel_id (str): The unique identifier of the travel document.

    Returns:
        str: A formatted, multi-line summary of the passport details including:
             - Employee ID
             - Travel ID
             - Visa ID
             - Travel Start Date
             - Travel End Date

             If no data is found, returns a descriptive error message.
    """
    travel_info = TRAVEL_TABLE.get(travel_id)
    if not travel_info:
        return f"Travel details are not available with travel id {travel_id}."

    return (
        f"Employee ID: {travel_info['employee_id']}\n"
        f"Travel ID: {travel_id}\n"
        f"Travel Start Date: {travel_info['start_dt']}\n"
        f"Travel End Date: {travel_info['end_dt']}\n"
    )

if __name__ == "__main__":
    """
    Entry point for running the MCP server locally.
    The server communicates over stdio and is intended
    to be launched by an MCP-compatible client such as VS Code AI Toolkit.
    """
    mcp.run(transport="stdio")
    #mcp.run(transport="streamable-http", path="/mcp")
    #mcp.run(transport="streamable-http", host="0.0.0.0", port=9080, path="/mcp")
    #uvicorn.run(mcp_app, host="0.0.0.0", port=9080)
