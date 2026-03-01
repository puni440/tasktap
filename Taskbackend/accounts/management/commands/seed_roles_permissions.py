from django.core.management.base import BaseCommand
from accounts.models import Role, Permission, RolePermission


class Command(BaseCommand):
    help = "Seed default roles and permissions"

    def handle(self, *args, **kwargs):

        roles_permissions = {
            "WORKER": [
                "view_work",
                "search_work",
                "apply_work",
                "view_own_work",
            ],
            "POSTER": [
                "create_work",
                "edit_own_work",
                "delete_own_work",
                "view_applicants",
                "assign_work",
            ],
            "ADMIN": [
                "manage_users",
                "assign_roles",
                "manage_roles",
                "manage_permissions",
                "view_all_work",
                "delete_any_work",
            ],
        }

        for role_name, permissions in roles_permissions.items():
            role, _ = Role.objects.get_or_create(
                name=role_name,
                defaults={"description": f"{role_name} role"}
            )

            for perm_code in permissions:
                permission, _ = Permission.objects.get_or_create(
                    code=perm_code,
                    defaults={"description": perm_code.replace("_", " ").title()}
                )

                RolePermission.objects.get_or_create(
                    role=role,
                    permission=permission
                )

        self.stdout.write(self.style.SUCCESS(" Roles & Permissions seeded successfully"))
