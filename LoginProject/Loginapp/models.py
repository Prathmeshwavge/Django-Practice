from django.db import models

# Create your models here.
class UserInfo(models.Model):
    username = models.CharField(max_length = 250, primary_key = True)
    password = models.CharField(max_length = 250)
    mobile_no = models.BigIntegerField ()
    created_at = models.DateField(auto_now_add = True, null = True)

    class Meta:
        db_table = "userinfo"
