from datacenter.models import Visit
from django.shortcuts import render
from django.utils import timezone


def format_duration(duration):
    total_seconds = int(duration.total_seconds())
    hours, remainder = divmod(total_seconds, 3600)
    minutes, _ = divmod(remainder, 60)
    return f'{hours}:{minutes:02}'


def get_duration(visit):
    entered_at = timezone.localtime(visit.entered_at)
    leaved_at = timezone.localtime(visit.leaved_at) \
        if visit.leaved_at else timezone.now()
    return leaved_at - entered_at


def is_visit_long(visit, minutes=60):
    duration = get_duration(visit)
    duration_minutes = duration.total_seconds() // 60
    return duration_minutes > minutes


def storage_information_view(request):
    active_visits = Visit.objects.filter(leaved_at__isnull=True)
    non_closed_visits = []

    for visit in active_visits:
        duration = get_duration(visit)
        formatted_duration = format_duration(duration)

        visit_info = {
            "who_entered": visit.passcard.owner_name,
            "entered_at": visit.entered_at,
            "duration": formatted_duration,
            "is_strange": is_visit_long(visit)
        }
        non_closed_visits.append(visit_info)

    context = {
        'non_closed_visits': non_closed_visits,
    }
    return render(request, 'storage_information.html', context)
