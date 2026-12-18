
class DatabaseAppsRouter:

    MYSQL_APPS = {'my_mysql_app', 'analytics'}

    def db_for_read(self, model, **hints):
        """Чтение: MySQL приложения идут в MySQL, PostgreSQL — на реплику."""
        if model._meta.app_label in self.MYSQL_APPS:
            return 'mysql_db'

        return 'postgres_replica'

    def db_for_write(self, model, **hints):
        """Запись: строго на Мастер (default) или в отказоустойчивый MySQL."""
        if model._meta.app_label in self.MYSQL_APPS:
            return 'mysql_db'
        return 'default'

    def allow_relation(self, obj1, obj2, **hints):
        obj1_in_mysql = obj1._meta.app_label in self.MYSQL_APPS
        obj2_in_mysql = obj2._meta.app_label in self.MYSQL_APPS
        if obj1_in_mysql == obj2_in_mysql:
            return True
        return False

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label in self.MYSQL_APPS:
            return db == 'mysql_db'
        return db == 'default'
