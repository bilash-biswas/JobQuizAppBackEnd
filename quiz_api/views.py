from django.shortcuts import render
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from django.shortcuts import get_object_or_404
from .models import Question, Quiz, Option
from .serializers import QuestionSerializer, QuizSerializer, QuizSubmissionSerializer, LoginSerializer, SignUpSerializer, UserSerializer
from rest_framework import status

@api_view(['POST'])
@permission_classes([AllowAny])
def signup_view(request):
    if request.method == 'POST':
        serializer = SignUpSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            
            token, created = Token.objects.get_or_create(user=user)
            
            return Response({
                "user": UserSerializer(user).data,
                "token": token.key,
                "message": "User created successfully"
            }, status=status.HTTP_201_CREATED)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    if request.method == "POST":
        serializer = LoginSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.validated_data['user']
            token, created = Token.objects.get_or_create(user=user)
            
            return Response({
                "user": UserSerializer(user).data,
                "token": token.key,
                "message": "Login successful"
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
@api_view(['GET'])
def user_profile_view(request):
    user = request.user
    serializer = UserSerializer(user)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    try: 
        request.user.auth_token.delete()
        return Response({"message": "Logged out successfully"}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

# @api_view(['POST'])
# def login_view(request):
#     username = request.data.get('username')
#     password = request.data.get('password')
    
#     # Check if user exists and password is correct
#     try:
#         user = User.objects.get(username=username)
#     except User.DoesNotExist:
#         return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
    
#     if not user.check_password(password):
#         return Response({"error": "Wrong password"}, status=status.HTTP_400_BAD_REQUEST)
    
#     token, created = Token.objects.get_or_create(user=user)
#     return Response({"token": token.key, "user_id": user.id})


@api_view(['GET'])
def test_endpoint(request):
    print("=== TEST ENDPOINT CALLED ===")
    return Response({"message": "Test endpoint works!", "user": str(request.user)})

# @api_view(['GET'])
# @authentication_classes([TokenAuthentication])
# @permission_classes([IsAuthenticated])
# def quiz_list_view(request):
#     quizzes = Quiz.objects.all()
#     serializer = QuizSerializer(quizzes, many=True)
#     print(serializer.data)
#     return Response(serializer.data)

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
def quiz_list_view(request):
    print(f"=== QUIZ LIST VIEW CALLED ===")
    print(f"User: {request.user}")
    print(f"Authenticated: {request.user.is_authenticated}")
    print(f"Auth header: {request.META.get('HTTP_AUTHORIZATION')}")
    
    quizzes = Quiz.objects.all()
    print(f"Found {quizzes.count()} quizzes")
    
    serializer = QuizSerializer(quizzes, many=True)
    print(f"Serialized data: {serializer.data}")
    return Response(serializer.data)

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
def quiz_detail_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    serializer = QuizSerializer(quiz)
    
    return Response(serializer.data)

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
def submit_quiz_view(request, quiz_id):
    print(f"=== SUBMIT QUIZ VIEW CALLED ===")
    print(f"User: {request.user}")
    print(f"Authenticated: {request.user.is_authenticated}")
    print(f"Auth header: {request.META.get('HTTP_AUTHORIZATION')}")
    print(f"Request data: {request.data}")
    quiz = get_object_or_404(Quiz, id=quiz_id)
    serializer = QuizSubmissionSerializer(data=request.data)
    
    if serializer.is_valid():
        user_answers = serializer.validated_data['answers']
        score = 0
        total_questions = quiz.questions.count()
        
        for answer in user_answers:
            question_id = answer.get('question_id')
            selected_option_id = answer.get('selected_option_id')
            
            try:
                question = Question.objects.get(id=question_id, quiz=quiz)
                correct_option = Option.objects.get(question=question, is_correct=True)
                if selected_option_id == correct_option.id:
                    score += 1
            except (Question.DoesNotExist, Option.DoesNotExist):
                continue
        
        return Response({
            "score": score,
            "total_questions": total_questions,
            "percentage": (score / total_questions * 100) if total_questions > 0 else 0,
            "message": f"You got {score} out of {total_questions} correct!"
        })
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)