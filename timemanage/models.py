from django.db import models


class ActiveTimer(models.Model):
    user = models.OneToOneField('Users', models.DO_NOTHING, primary_key=True)
    task = models.ForeignKey('Tasks', models.DO_NOTHING)
    start_time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'active_timer'


class Comments(models.Model):
    user = models.ForeignKey('Users', models.DO_NOTHING)
    task = models.ForeignKey('Tasks', models.DO_NOTHING)
    content = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'comments'


class Departments(models.Model):
    department_name = models.CharField(unique=True, max_length=128)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'departments'


class Projects(models.Model):
    project_name = models.CharField(max_length=128)
    manager = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'projects'


class Tasks(models.Model):
    title = models.CharField(max_length=256)
    project = models.ForeignKey(Projects, models.DO_NOTHING)
    assigned_to = models.ForeignKey('Users', models.DO_NOTHING, db_column='assigned_to', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    priority = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    status = models.CharField(max_length=20)

    class Meta:
        managed = False
        db_table = 'tasks'


class TimeEntries(models.Model):
    user = models.ForeignKey('Users', models.DO_NOTHING)
    task = models.ForeignKey(Tasks, models.DO_NOTHING)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    duration_minutes = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'time_entries'


class Users(models.Model):
    full_name = models.CharField(max_length=128)
    email = models.CharField(unique=True, max_length=128)
    password_hash = models.CharField(max_length=255)
    role = models.CharField(max_length=20)
    department = models.ForeignKey(Departments, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'