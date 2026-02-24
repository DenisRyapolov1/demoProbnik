import csv
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import Profile


class Command(BaseCommand):
    help = 'Импорт пользователей из CSV'

    def handle(self, *args, **kwargs):

        with open('users.csv', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')

            for row in reader:

                full_name = row['ФИО']
                email = row['Логин']
                password = row['Пароль']
                role_text = row['Роль сотрудника']

                username = email

                if not User.objects.filter(username=username).exists():

                    user = User.objects.create_user(
                        username=username,
                        email=email,
                        password=password
                    )

                    parts = full_name.split()

                    if len(parts) >= 2:
                        user.last_name = parts[0]
                        user.first_name = parts[1]

                    user.save()

                    profile = user.profile

                    if role_text == 'Администратор':
                        profile.role = 'admin'
                        user.is_staff = True
                        user.is_superuser = True

                    elif role_text == 'Менеджер':
                        profile.role = 'manager'
                        user.is_staff = True

                    else:
                        profile.role = 'client'

                    user.save()
                    profile.save()

        self.stdout.write(self.style.SUCCESS('Импорт пользователей завершён!'))