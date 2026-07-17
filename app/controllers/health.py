from app.core.config import get_settings


class HealthController:
    def status(self) -> dict:
        settings = get_settings()
        return {
            "status": "ok",
            "service": settings.app_name,
            "version": settings.app_version,
        }


health_controller = HealthController()
