from tortoise import fields
from tortoise.models import Model

class User(Model):
    id = fields.IntField(pk=True)
    telegram_id = fields.CharField(max_length=200, unique=True, index=True)
    chat_id = fields.CharField(max_length=200, unique=True, index=True)
    last_name = fields.CharField(max_length=250, null=True)
    username = fields.CharField(max_length=50, null=True)
    type = fields.IntField()
    step = fields.CharField(max_length=200, null=True)
    step_under = fields.CharField(max_length=200, null=True)
    phone_number = fields.CharField(max_length=200, null=True)

    class Meta:
        table = "user_user"
