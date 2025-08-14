-- AI Storyteller Mod

-- Request the HTTP API. This will only succeed if the mod is added to secure.http_mods.
local http = core.request_http_api()

if not http then
    core.log("error", "[ai_storyteller] This mod requires the 'http_mods' privilege to be granted. Please add 'ai_storyteller' to the secure.http_mods setting in your minetest.conf.")
    return
end

core.register_chatcommand("ai", {
    params = "<prompt>",
    description = "Send a prompt to the AI storyteller.",
    func = function(name, param)
        if not param or param == "" then
            return false, "Please provide a prompt after the command. e.g., /ai a dark forest appears"
        end

        local player = core.get_player_by_name(name)
        if not player then
            return false, "Player not found."
        end

        core.chat_send_player(name, "Sending prompt to the AI: '" .. param .. "'")

        local url = "http://127.0.0.1:5001/generate"
        local request_body = core.write_json({ prompt = param })
        local headers = {
            "Content-Type: application/json"
        }

        http.fetch({
            url = url,
            method = "POST",
            extra_headers = headers,
            data = request_body,
            timeout = 5, -- 5 second timeout
        }, function(result)
            if not result or not result.succeeded or result.code ~= 200 then
                core.chat_send_player(name, "[AI Storyteller] Error: Could not connect to the AI backend. Make sure it is running.")
                if result then
                    core.log("error", "[ai_storyteller] HTTP request failed with code: " .. tostring(result.code))
                    core.log("error", "[ai_storyteller] Response body: " .. tostring(result.data))
                end
                return
            end

            local response_table = core.parse_json(result.data)
            if not response_table or not response_table.story_text then
                core.chat_send_player(name, "[AI Storyteller] Error: Received an invalid response from the AI backend.")
                core.log("error", "[ai_storyteller] Invalid JSON response: " .. tostring(result.data))
                return
            end

            local story_text = response_table.story_text
            core.chat_send_player(name, "[AI]: " .. story_text)
        end)

        return true, "Prompt sent to the AI. Please wait for a response."
    end,
})

core.log("action", "[ai_storyteller] Mod loaded. Use /ai <prompt> to interact with the AI.")
