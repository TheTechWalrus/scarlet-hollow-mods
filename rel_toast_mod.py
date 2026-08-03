transform rel_toast_mod_toast_fade:
    on show:
        alpha 0.0
        linear 0.25 alpha 1.0
    on hide:
        linear 0.25 alpha 0.0

screen rel_toast_mod_notify(message_list):
    zorder 100 
    
    frame:
        at rel_toast_mod_toast_fade
        background "#0008"
        xalign 1.0
        yalign 0.0
        padding (10, 10)
        vbox:
            spacing 5
            for msg in message_list:
                text msg 

    timer 5 action Hide("rel_toast_mod_notify")

init python:
    __rel_toast_mod__axes = [
        "adversarial","agreeable","bold","closed","dull",
        "insightful","open","passive","reliable","unreliable"
    ]

    __rel_toast_mod__colors = {
        "kaneeka": "#5C4033",   # dark brown
        "oscar": "#D2B48C",     # light brown
        "tabitha": "#D4AF37",   # dark yellow
        "sybil": "#D8BFD8",     # slightly purplish white
        "duke": "#ADD8E6",      # light blue
        "avery": "#FFFF00",     # yellow
        "reese": "#2F4F4F",     # dark grey
        "stella": "#FF6961",    # pastel red
        "wayne": "#D3D3D3"      # light grey
    }

    __rel_toast_mod__pos_color = "#6fda44"
    __rel_toast_mod__neg_color = "#ff6b6b"
    __rel_toast_mod__rel_color = "#FFFFFF"
    
    def __rel_toast_mod__initialize(_=None):
        global __rel_toast_mod__dicts, __rel_toast_mod__last

        __rel_toast_mod__dicts = {
            "kaneeka": getattr(store,"kaneeka_relationship", {}),
            "sybil": getattr(store,"sybil_relationship", {}),
            "avery": getattr(store,"avery_relationship", {}),
            "duke": getattr(store,"duke_relationship", {}),
            "reese": getattr(store,"reese_relationship", {}),
            "stella": getattr(store,"stella_relationship", {}),
            "wayne": getattr(store,"wayne_relationship", {}),
            "tabitha": getattr(store,"tabitha_relationship", {}),
            "oscar": getattr(store,"oscar_relationship", {})
        }

        __rel_toast_mod__last = {
            char: {axis: d.get(axis,0) for axis in __rel_toast_mod__axes}
            for char,d in __rel_toast_mod__dicts.items()
        }

    def __rel_toast_mod__watcher():          
        if not hasattr(store, "__rel_toast_mod__dicts"):
            __rel_toast_mod__initialize()

        notifications = []
        for char in sorted(__rel_toast_mod__dicts.keys()):
            cur_dict = __rel_toast_mod__dicts[char]
            last_dict = __rel_toast_mod__last[char]
            char_col = __rel_toast_mod__colors.get(char, "#FFFFFF")

            for axis in __rel_toast_mod__axes:
                current = cur_dict.get(axis,0)
                prev = last_dict.get(axis,current)
                
                if current != prev:
                    delta = current - prev
                    sign = "+" if delta > 0 else "-"
                    col = __rel_toast_mod__pos_color if delta > 0 else __rel_toast_mod__neg_color
                    notifications.append(f"{{color={char_col}}}{char.capitalize()}{{/color}}: {{color={__rel_toast_mod__rel_color}}}{axis}{{/color}}  {{color={col}}}{sign}{abs(delta)}{{/color}}")
                    last_dict[axis] = current


        if notifications:
            renpy.show_screen("rel_toast_mod_notify", message_list=notifications)

    config.after_load_callbacks.append(__rel_toast_mod__initialize)
    
    if not getattr(store, "__rel_toast_mod__say_hooked", False):
        import renpy.exports as renpy_exports
    
        __rel_toast_mod__orig_say = renpy_exports.say

        def __rel_toast_mod__say_wrapper(who, what, *args, **kwargs):
            result = __rel_toast_mod__orig_say(who, what, *args, **kwargs)
            __rel_toast_mod__watcher()
            return result

        renpy_exports.say = __rel_toast_mod__say_wrapper
        __rel_toast_mod__say_hooked = True


init python in rel_toast_mod:
    changelog = """
v1.0.0
    - Release."""

    if hasattr(renpy.store, "modmanager"):
        renpy.store.modmanager.register_mod(
            name= "Relationship toasts",
            internal="rel_toast_mod",
            version= "1.0.0",
            author= "TheQuietShifting",
            settings= "rel_toast_mod_settings",
            changelog=changelog
        )

screen rel_toast_mod_settings():
    text "Hello. No settings for you. Take it or leave it."
    text "On a serious note, I hope you enjoy."
    text "If you have any suggestions, feel free to post them in the appropriate channel."
    text "I don't know what it is, but I'll hopefully get a notification somewhere, somehow."
    text "Lastly, use this at your own risk. Some crashes are possible, though it's been working relatively stable for me."
    text "Regardless, save corruption should not happen no matter what, as no persistent changes are made by the mod."