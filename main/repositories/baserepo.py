class BaseRepository:
    def __init__(self, model):
        self.model = model
    def get_all(self):
        return self.model.objects.all()
    def create(self, data):
        return self.model.objects.create(**data)