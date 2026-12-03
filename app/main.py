from fastapi import FastAPI
from app.routes.signup import signup_router
from app.services.lifespan import lifespan
from app.routes.login import login_router
from app.routes.myprofile import profile_router
from app.routes.update_profile import update_router
from app.routes.dashboard import dashboard_router
from app.routes.public import public_router
from app.routes.logout import logout_router

app = FastAPI(lifespan=lifespan, title="SkillBridge API", version="1.0.0")

app.include_router(signup_router)
app.include_router(login_router)
app.include_router(profile_router)
app.include_router(update_router)
app.include_router(dashboard_router)
app.include_router(public_router)
app.include_router(logout_router)