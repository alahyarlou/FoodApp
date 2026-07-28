from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Category, FoodItem


def index(request):
    categories = Category.objects.order_by("name")[:6]

    latest_food = FoodItem.objects.select_related("category").order_by(
        "-rate", "-created_at"
    )[:4]

    context = {
        "categories": categories,
        "latest_food": latest_food,
    }
    return render(request, "food/index.html", context)


def food_detail(request, id):
    food = get_object_or_404(FoodItem, pk=id)
    return render(
        request,
        "food/food_detail.html",
        {"food": food},
    )


def search_food(request):
    pass


def food_menu(request):
    search_query = request.GET.get("q", "").strip()

    search_results = FoodItem.objects.all()

    if search_query:
        search_results = (
            FoodItem.objects.select_related("category")
            .filter(
                Q(name__icontains=search_query)
                | Q(description__icontains=search_query)
                | Q(category__name__icontains=search_query)
            )
            .order_by("-created_at")[:12]
        )
    context = {"search_query": search_query, "foods": search_results}
    return render(request, "food/menu.html", context)


def category(request):
    categories = Category.objects.order_by("name")[:6]
    context = {"categories": categories}
    return render(request, "food/categories.html", context)


def category_detail(request, slug):
    category = Category.objects.filter(slug == slug)
    context = {"category": category}

    return render(request, "food/category_detail.html", context)
