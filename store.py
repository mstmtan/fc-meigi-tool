from auth import supabase_configured

if supabase_configured():
    from supabase_store import (  # noqa: F401
        create_event,
        create_member,
        delete_event,
        delete_member,
        get_member,
        init_db,
        list_events,
        list_members,
        list_results,
        replace_members,
        save_results,
        update_member,
    )
else:
    from database import (  # noqa: F401
        create_event,
        create_member,
        delete_event,
        delete_member,
        get_member,
        init_db,
        list_events,
        list_members,
        list_results,
        replace_members,
        save_results,
        update_member,
    )
