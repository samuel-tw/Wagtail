from django.conf import settings
from django.urls import path, include
from django.contrib import admin
from django.conf.urls.i18n import i18n_patterns

from wagtail.admin import urls as wagtailadmin_urls
from wagtail import urls as wagtail_urls
from wagtail.documents import urls as wagtaildocs_urls

from search import views as search_views


# ---------------------------------------------------------
# 多語 URL 設定
# ---------------------------------------------------------

# Django 內建語系切換（提供 /i18n/setlang/）
urlpatterns = [
    path("i18n/", include("django.conf.urls.i18n")),
]

# ✅ 前台多語，後台共用同一入口
urlpatterns += i18n_patterns(
    # Django 後台
    path("django-admin/", admin.site.urls),

    # Wagtail 後台
    path("admin/", include(wagtailadmin_urls)),

    # 文件管理
    path("documents/", include(wagtaildocs_urls)),

    # 搜尋功能（你自定義的）
    path("search/", search_views.search, name="search"),

    # 最後一條：Wagtail 前台頁面路由
    path("", include(wagtail_urls)),
)


# ---------------------------------------------------------
# 開發模式：靜態檔與媒體檔
# ---------------------------------------------------------
if settings.DEBUG:
    from django.conf.urls.static import static
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
