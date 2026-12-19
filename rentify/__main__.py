from .services.kendaraan_service import KendaraanService
from .views.kendaraan_view import KendaraanView

KendaraanView(KendaraanService()).menu()