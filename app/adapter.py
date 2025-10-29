from allauth.account.adapter import DefaultAccountAdapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.contrib.auth import get_user_model
from django.shortcuts import redirect

User = get_user_model()

class MyAccountAdapter(DefaultAccountAdapter):
    """Prevents Django-Allauth from displaying messages"""
    def add_message(self, request, level, message_template, message_context=None, extra_tags=""):
        pass

class MySocialAccountAdapter(DefaultSocialAccountAdapter):
    """Automatically links social accounts with existing users"""
    def pre_social_login(self, request, sociallogin):
        if sociallogin.user.email:
            try:
                user = User.objects.get(email=sociallogin.user.email)
                sociallogin.connect(request, user)
            except User.DoesNotExist:
                pass  # Allow signup if user does not exist

    def is_open_for_signup(self, request, sociallogin):
        """Prevents duplicate signups if email already exists"""
        if sociallogin.user.email:
            if User.objects.filter(email=sociallogin.user.email).exists():
                return False  
        return True  
