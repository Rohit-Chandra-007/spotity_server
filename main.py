from app.app import app  # noqa: F401


def _run_uvicorn(host: str, port: int, reload: bool = False) -> None:
    import uvicorn

    # Keep import path the same so existing scripts work
    uvicorn.run("main:app", host=host, port=port, reload=reload)


def run() -> None:
    """Used by project script 'server-start'"""
    _run_uvicorn(host="0.0.0.0", port=8000, reload=True)


def run_dev() -> None:
    """Used by project script 'server-dev'"""
    _run_uvicorn(host="127.0.0.1", port=8000, reload=True)


def run_prod() -> None:
    """Used by project script 'server-prod'"""
    _run_uvicorn(host="0.0.0.0", port=8000, reload=False)


if __name__ == "__main__":
    run_dev()
