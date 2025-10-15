from components.users.controller import user_router, protected_router
from components.inventory_master.controller import inventory_router
from components.notifications.controller import notifier_router
from components.media.controller import media_router


def init_routes(app):
    applicationName = "backend"
    applicationVersion = "/api/v1/"
    applicationBaseUrl = "/" + applicationName + applicationVersion

    app.include_router(user_router, tags=["Users"],prefix=applicationBaseUrl+'user')
    app.include_router(protected_router, tags=["Users"],prefix=applicationBaseUrl+'user')

    app.include_router(inventory_router, tags=["Inventory"],prefix=applicationBaseUrl+'inventory')

    app.include_router(notifier_router, tags=["Notifications"],prefix=applicationBaseUrl+'notify')
    app.include_router(media_router, tags=["Media"],prefix=applicationBaseUrl+'media')
    
    
    
    