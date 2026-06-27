from app.modules.user.router import router as UserRouter
from app.modules.auth.router import router as AuthRouter


all_router = [
    UserRouter,
    AuthRouter,
]