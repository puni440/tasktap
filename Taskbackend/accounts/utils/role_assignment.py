from accounts.models import Role, UserRole


def assign_default_worker_role(user):
    """
    Assign WORKER role to a newly registered user
    """
    worker_role = Role.objects.get(name="WORKER")

    UserRole.objects.get_or_create(
        user=user,
        role=worker_role
    )
