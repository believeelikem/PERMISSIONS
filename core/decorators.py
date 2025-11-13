from django.http import HttpResponse
def group_required(group):
    def decorator(view_func):
        def wrapped(request,*args,**kwargs):
            if request.user.groups.filter(name__icontains = group):
                return view_func(request,*args, **kwargs)
            else:
                return HttpResponse(f" You arent part of {group}")
        return wrapped
    return decorator


