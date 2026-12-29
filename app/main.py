from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.openapi.docs import get_swagger_ui_html
from app.api.routers.transactions import router as transactions_router
from app.api.routers.users import router as users_router
from app.api.routers.authentication import router as authentication_router



app = FastAPI(docs_url=None)

app.include_router(users_router)
app.include_router(transactions_router)
app.include_router(authentication_router)

@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html() -> HTMLResponse:
    # 1. Generate the standard Swagger UI HTML
    html_response = get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - Swagger UI",
    )
    html_content = html_response.body.decode("utf-8")

    # 2. Define your JS requestInterceptor (e.g., auto-generating a UUID header)
    interceptor_js = """
        requestInterceptor: (req) => {
            if (!req.headers['Idempotency-Key']) {
                req.headers['Idempotency-Key'] = crypto.randomUUID();
            }
            return req;
        },
    """

    # 3. Inject the interceptor into SwaggerUIBundle initialization
    target = "dom_id: '#swagger-ui',"
    modified_html = html_content.replace(target, f"{target}\n{interceptor_js}")

    return HTMLResponse(content=modified_html)