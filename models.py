from tortoise import fields
from tortoise.models import Model

class User(Model):
    id = fields.IntField(pk=True)
<<<<<<< HEAD
    telegram_id = fields.CharField(max_length=100, unique=True, index=True)
    chat_id = fields.CharField(max_length=100, null=True)
    last_name = fields.CharField(max_length=255, null=True)
    username = fields.CharField(max_length=255, null=True)
=======
    telegram_id = fields.CharField(max_length=200, unique=True, index=True)
    chat_id = fields.CharField(max_length=200, unique=True, index=True)
    last_name = fields.CharField(max_length=250, null=True)
    username = fields.CharField(max_length=50, null=True)
>>>>>>> 1f544c6dffb3099f868808b338b232eb5065c488
    type = fields.IntField()
    step = fields.CharField(max_length=200, null=True)
    step_under = fields.CharField(max_length=200, null=True)

    class Meta:
        table = "user_user"
