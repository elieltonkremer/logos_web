import uvicorn

def run():
    """
    Runs the uvicorn server.
    """
    uvicorn.run("logos_cdi.app:app", host="127.0.0.1", port=8000, reload=True)
