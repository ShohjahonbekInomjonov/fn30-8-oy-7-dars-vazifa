from .views import (UserViewSet, CustomerViewSet, DeliveryViewSet, DishViewSet, DriverViewSet, 
                    MenuViewSet, OrderViewSet, PaymentViewSet, RestaurantViewSet, ReviewViewSet,
                    LikeViewSet, CommentViewSet) 
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('users', UserViewSet)
router.register('restaurans', RestaurantViewSet)
router.register('customers', CustomerViewSet)
router.register('deliveries', DeliveryViewSet)
router.register('dishes', DishViewSet)
router.register('drivers', DriverViewSet)
router.register('menus', MenuViewSet)
router.register('orders', OrderViewSet)
router.register('payments', PaymentViewSet)
router.register('reviews', ReviewViewSet)
router.register('likes', LikeViewSet)
router.register('comments', CommentViewSet)

urlpatterns = router.urls