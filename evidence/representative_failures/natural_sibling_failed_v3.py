def select_action(state, observation):
    context = observation["context"]
    target = observation["target_motion"]
    mapping = state.get(context, {})
    selected_command = None
    for command, motion in mapping.items():
        if motion == target:
            selected_command = command
            break
    if selected_command is not None:
        return {"action": selected_command, "predicted_motion": mapping[selected_command]}
    fallback_commands = [c for c in mapping.keys() if c]
    if not fallback_commands:
        default_cmd = target
        return {"action": default_cmd, "predicted_motion": target}
    default_cmd = fallback_commands[0]
    # Fix: Use a command from valid_actions that is not in the current mapping to ensure new feedback
    if default_cmd in observation["valid_actions"] and default_cmd not in mapping:
        default_cmd = next((c for c in observation["valid_actions"] if c not in mapping), default_cmd)
    return {"action": default_cmd, "predicted_motion": mapping.get(default_cmd, target)}
