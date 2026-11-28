from django.contrib import admin
from huey.contrib.djhuey.stats.admin import HueyDashboardAdmin
from huey.contrib.djhuey.stats.models import HueyDashboard


class StaffViewHueyDashboardAdmin(HueyDashboardAdmin):
    """Staff can inspect the dashboard; flush/revoke still need change_hueydashboard."""

    def has_module_permission(self, request) -> bool:
        return bool(getattr(request.user, "is_active", False) and getattr(request.user, "is_staff", False))

    def has_view_permission(self, request, obj=None) -> bool:
        return bool(getattr(request.user, "is_active", False) and getattr(request.user, "is_staff", False))


admin.site.unregister(HueyDashboard)
admin.site.register(HueyDashboard, StaffViewHueyDashboardAdmin)
