from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer

@api_view(['POST'])
def register(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum
from .models import Transaction
from .serializers import TransactionSerializer


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def transaction_list(request):

    user = request.user

    # GET all transactions
    if request.method == 'GET':
        transactions = Transaction.objects.filter(user=user)
        serializer = TransactionSerializer(transactions, many=True)
        return Response(serializer.data)


    # ADD transaction
    if request.method == 'POST':

        transaction_type = request.data.get('type')
        amount = float(request.data.get('amount'))

        # calculate totals
        total_income = Transaction.objects.filter(
            user=user, type='income'
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        total_expense = Transaction.objects.filter(
            user=user, type='expense'
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        balance = total_income - total_expense

        # 🔴 business rule
        if transaction_type == 'expense' and amount > balance:
            return Response(
                {"error": "Insufficient balance"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = TransactionSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data)

        return Response(serializer.errors)
from django.db.models import Sum
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Transaction


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def summary(request):

    user = request.user

    total_income = Transaction.objects.filter(
        user=user, type='income'
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    total_expense = Transaction.objects.filter(
        user=user, type='expense'
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    balance = total_income - total_expense

    return Response({
        "total_income": total_income,
        "total_expense": total_expense,
        "current_balance": balance
    })

