from rest_framework import serializers
from .models import Question, Quiz, Option
from .models import CustomUser
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
  class Meta: 
    model = CustomUser
    fields = ['id', 'username', 'email', 'first_name', 'last_name', 'phone', 'created_at']
    
class LoginSerializer(serializers.Serializer):
  username = serializers.CharField()
  password = serializers.CharField()
  
  def validate(self, data):
    username = data.get('username')
    password = data.get('password')
    
    if username and password:
      user = authenticate(username=username, password=password)
      if user:
        if user.is_active:
          data['user'] = user
        else:
          raise serializers.ValidationError("User account is disabled.")
      else:
        raise serializers.ValidationError("Unable to log in with provided credentials.")
    else:
      raise serializers.ValidationError("Must include 'username' and 'password'.")
    return data
  
class SignUpSerializer(serializers.ModelSerializer):
  password = serializers.CharField(write_only=True, min_length=6)
  confirm_password = serializers.CharField(write_only=True)
  
  class Meta:
    model = CustomUser
    fields = ['username', 'email', 'first_name', 'last_name', 'phone', 'password', 'confirm_password']
    
  def validate(self, data):
    if data['password'] != data['confirm_password']:
      raise serializers.ValidationError("Passwords do not match.")
    return data
  
  def create(self, validated_data):
    validated_data.pop('confirm_password')
    user = CustomUser.objects.create_user(
      username=validated_data['username'],
      email=validated_data.get('email', ''),
      password=validated_data['password'],
      first_name=validated_data.get('first_name', ''),
      last_name=validated_data.get('last_name', ''),
      phone=validated_data.get('phone', ''),
    )
    return user
  
  
class OptionSerializer(serializers.ModelSerializer):
  class Meta:
    model = Option
    fields = ['id', 'text', 'is_correct']
    
class QuestionSerializer(serializers.ModelSerializer):
  options = OptionSerializer(many=True, read_only=True)
  class Meta:
    model = Question
    fields = ['id', 'text', 'options']
    
class QuizSerializer(serializers.ModelSerializer):
  questions_count = serializers.IntegerField(source='questions.count', read_only=True)
  questions = QuestionSerializer(many=True, read_only=True)
  class Meta:
    model = Quiz
    fields = ['id', 'title', 'category', 'description', 'time_limit_minutes', 'questions_count', 'questions']

  
  
class QuizSubmissionSerializer(serializers.Serializer):
  answers = serializers.ListField(child=serializers.DictField())