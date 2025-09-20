from django.urls import path
from .views import TransactionListCreateview, TransactioDetailView, transaction_summary


urlpatterns = [
    path ("", TransactionListCreateview.as_view(), name="transaction-list-create"),
    path("<int:pk>/", TransactioDetailView.as_view(), name="transaction-detail"),
    path("sammary/", transaction_summary, name="transaction-summary"),
]