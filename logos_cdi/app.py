from starlette.applications import Starlette
from starlette.routing import Route
from logos_cdi.resolvers.call_resolver import CallResolver

resolver = CallResolver()

routes = [
    Route("/hello", endpoint=resolver.hello)
]

app = Starlette(debug=True, routes=routes)
