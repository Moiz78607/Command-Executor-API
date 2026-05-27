import subprocess

from click import command


def execute_command(command: list):
    """
    Executes a predefined Linux command safely.
    """

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )

        return {
            "success": True,
            "command": " ".join(command),
            "output": result.stdout.strip()
        }

    except subprocess.CalledProcessError as e:
        return {
            "success": False,
            "command": " ".join(command),
            "error": e.stderr.strip() if e.stderr else str(e)
        }

    except Exception as e:
        return {
            "success": False,
            "command": " ".join(command),
            "error": str(e)
        }
    
