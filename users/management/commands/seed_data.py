from django.core.management.base import BaseCommand

from projects.models import Project
from users.models import User


class Command(BaseCommand):
    help = "Creates demo users and demo projects"

    def handle(self, *args, **kwargs):
        admin, created = User.objects.get_or_create(
            email="admin@gmail.com",
            defaults={
                "name": "Admin",
                "surname": "Admin",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        if created:
            admin.set_password("Admin12345")
            admin.save()

        user_1, created = User.objects.get_or_create(
            email="maksim.dev@example.com",
            defaults={
                "name": "Максим",
                "surname": "Орлов",
                "about": "Python-разработчик. Интересуюсь backend-сервисами, API и базами данных.",
                "phone": "+79991001001",
                "github_url": "https://github.com/maksim-orlov",
            },
        )
        if created:
            user_1.set_password("Test12345")
            user_1.save()

        user_2, created = User.objects.get_or_create(
            email="sofia.ui@example.com",
            defaults={
                "name": "София",
                "surname": "Лебедева",
                "about": "Frontend-разработчик. Люблю чистые интерфейсы и удобную навигацию.",
                "phone": "+79991001002",
                "github_url": "https://github.com/sofia-lebedeva",
            },
        )
        if created:
            user_2.set_password("Test12345")
            user_2.save()

        user_3, created = User.objects.get_or_create(
            email="artem.fullstack@example.com",
            defaults={
                "name": "Артём",
                "surname": "Ковалёв",
                "about": "Fullstack-разработчик. Работаю с Django, PostgreSQL и Docker.",
                "phone": "+79991001003",
                "github_url": "https://github.com/artem-kovalev",
            },
        )
        if created:
            user_3.set_password("Test12345")
            user_3.save()

        project_1, _ = Project.objects.get_or_create(
            name="CodeCrew",
            owner=user_1,
            defaults={
                "description": (
                    "Сервис для поиска команды под учебные и pet-проекты. "
                    "Помогает быстро находить участников по интересам и опыту."
                ),
                "github_url": "https://github.com/maksim-orlov/codecrew",
                "status": Project.STATUS_OPEN,
            },
        )

        project_2, _ = Project.objects.get_or_create(
            name="Deadline Hub",
            owner=user_2,
            defaults={
                "description": (
                    "Приложение для отслеживания учебных дедлайнов, задач и личного прогресса."
                ),
                "github_url": "https://github.com/sofia-lebedeva/deadline-hub",
                "status": Project.STATUS_OPEN,
            },
        )

        project_3, _ = Project.objects.get_or_create(
            name="Dev Portfolio",
            owner=user_3,
            defaults={
                "description": (
                    "Платформа для оформления портфолио начинающего разработчика "
                    "с проектами, контактами и кратким описанием навыков."
                ),
                "github_url": "https://github.com/artem-kovalev/dev-portfolio",
                "status": Project.STATUS_OPEN,
            },
        )

        project_1.participants.add(user_2)
        project_2.participants.add(user_3)
        project_3.participants.add(user_1)

        user_1.favorites.add(project_2)
        user_2.favorites.add(project_3)
        user_3.favorites.add(project_1)

        self.stdout.write(
            self.style.SUCCESS("Demo data created successfully")
        )