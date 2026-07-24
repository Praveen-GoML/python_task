import time
import platform
import psutil

from datetime import datetime, timezone
from sqlalchemy import text

from db.data_base import SessionLocal
from services.aws.bedrock_service import BedrockService


START_TIME = time.time()


class HealthService:


    async def check_database(self):
        try:
            async with SessionLocal() as db:
                await db.execute(text("SELECT 1"))
            return {
                "status": "UP",
                "message": "Database connection successful"
            }
        except Exception as e:
            return {
                "status": "DOWN",
                "message": str(e)
            }

    def check_bedrock(self):
        try:
            import os
            if os.getenv("AWS_DEMO_MODE", "false").lower() in ("true", "1", "yes"):
                return {
                    "status": "UP",
                    "message": "AWS Bedrock running in Demo Mode (Mock)"
                }

            model_id = os.getenv("BEDROCK_MODEL_ID")
            access_key = os.getenv("AWS_ACCESS_KEY_ID") or os.getenv("AWS_ACCESS_KEY")
            secret_key = os.getenv("AWS_SECRET_ACCESS_KEY") or os.getenv("AWS_SECRET_KEY")
            region = os.getenv("AWS_REGION")

            if not model_id or not access_key or not secret_key or not region:
                return {
                    "status": "DOWN",
                    "message": "AWS Bedrock credentials or BEDROCK_MODEL_ID missing in environment"
                }

            service = BedrockService()
            if not service.client:
                return {
                    "status": "DOWN",
                    "message": "AWS Bedrock client failed to initialize"
                }

            return {
                "status": "UP",
                "message": "AWS Bedrock client initialized"
            }
        except Exception as e:
            return {
                "status": "DOWN",
                "message": str(e)
            }



    def system_info(self):

        memory = psutil.virtual_memory()
        disk = psutil.disk_usage("/")


        return {

            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat(),


            "uptime_seconds":
                int(
                    time.time()
                    -
                    START_TIME
                ),


            "system": {

                "os":
                    platform.system(),

                "python":
                    platform.python_version()
            },


            "cpu": {

                "usage":
                    psutil.cpu_percent(),

                "cores":
                    psutil.cpu_count()
            },


            "memory": {

                "usage_percent":
                    memory.percent
            },


            "disk": {

                "usage_percent":
                    disk.percent
            }
        }



    def health(self):

        return {

            "application":
                "Ticket Management API",

            "status":
                "UP",

            "system":
                self.system_info()
        }



    async def ready(self):

        db_status = await self.check_database()

        bedrock_status = self.check_bedrock()


        overall = (
            db_status["status"] == "UP"
            and
            bedrock_status["status"] == "UP"
        )


        return {

            "status":
                "READY" if overall else "NOT_READY",


            "dependencies": {

                "database":
                    db_status,


                "bedrock":
                    bedrock_status
            },


            "system":
                self.system_info()
        }