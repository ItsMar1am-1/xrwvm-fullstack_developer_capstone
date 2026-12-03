import json

from django.http import JsonResponse
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt

from .models import CarMake, CarModel
from .restapis import (
    get_request,
    post_review,
    analyze_review_sentiments
)


@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']

    user = authenticate(
        username=username,
        password=password
    )

    if user is not None:
        login(request, user)
        return JsonResponse({
            'userName': username,
            'status': 'Authenticated'
        })

    return JsonResponse({
        'userName': username,
        'status': 'Failed'
    })


def logout_request(request):
    username = request.user.username
    logout(request)

    return JsonResponse({
        'userName': username,
        'status': 'Logged out'
    })


@csrf_exempt
def registration(request):
    data = json.loads(request.body)

    username = data['userName']

    if User.objects.filter(username=username).exists():
        return JsonResponse({
            'status': 'User already exists'
        })

    user = User.objects.create_user(
        username=username,
        password=data['password'],
        first_name=data.get('firstName', ''),
        last_name=data.get('lastName', ''),
        email=data.get('email', '')
    )

    login(request, user)

    return JsonResponse({
        'userName': username,
        'status': 'Authenticated'
    })


def get_dealerships(request, state='All'):
    endpoint = '/fetchDealers'

    if state != 'All':
        endpoint += '/' + state

    dealers = get_request(endpoint)

    return JsonResponse({
        'status': 200,
        'dealers': dealers
    })


def get_dealer_details(request, dealer_id):
    dealer = get_request(
        '/fetchDealer/' + str(dealer_id)
    )

    return JsonResponse({
        'status': 200,
        'dealer': dealer
    })


def get_dealer_reviews(request, dealer_id):
    reviews = get_request(
        '/fetchReviews/dealer/' + str(dealer_id)
    )

    for review in reviews:
        try:
            result = analyze_review_sentiments(
                review['review']
            )
            review['sentiment'] = result['sentiment']
        except Exception:
            review['sentiment'] = 'neutral'

    return JsonResponse({
        'status': 200,
        'reviews': reviews
    })


def get_cars(request):
    cars = CarModel.objects.select_related('car_make').all()

    car_models = [
        {
            'CarMake': car.car_make.name,
            'CarModel': car.name,
            'CarType': car.type,
            'CarYear': car.year
        }
        for car in cars
    ]

    return JsonResponse({
        'status': 200,
        'CarModels': car_models,
        'CarMakes': list(
            CarMake.objects.values_list('name', flat=True)
        )
    })


@csrf_exempt
def add_review(request):
    if not request.user.is_authenticated:
        return JsonResponse({
            'status': 403
        }, status=403)

    if request.method != 'POST':
        return JsonResponse({
            'status': 405
        }, status=405)

    data = json.loads(request.body)

    data['name'] = (
        request.user.get_full_name()
        or request.user.username
    )

    review = post_review(data)

    return JsonResponse({
        'status': 200,
        'review': review
    })


def analyze_review(request, text):
    result = analyze_review_sentiments(text)
    return JsonResponse(result)
