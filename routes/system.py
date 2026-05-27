from fastapi import APIRouter
from fastapi.responses import JSONResponse

from utils.command_executor import execute_command

router = APIRouter()


@router.get("/uptime")
def get_uptime():
    result = execute_command(["uptime"])

    if result["success"]:
        return JSONResponse(status_code=200, content=result)

    return JSONResponse(status_code=500, content=result)


@router.get("/disk")
def get_disk_usage():
    result = execute_command(["df", "-h"])

    if result["success"]:
        return JSONResponse(status_code=200, content=result)

    return JSONResponse(status_code=500, content=result)


@router.get("/memory")
def get_memory_usage():
    result = execute_command(["free", "-m"])

    if result["success"]:
        return JSONResponse(status_code=200, content=result)

    return JSONResponse(status_code=500, content=result)


@router.get("/user")
def get_current_user():
    result = execute_command(["whoami"])

    if result["success"]:
        return JSONResponse(status_code=200, content=result)

    return JSONResponse(status_code=500, content=result)