from starlette.responses import PlainTextResponse

class CallResolver:
    async def hello(self, request):
        return PlainTextResponse("Hello, world!")
