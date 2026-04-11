# Requirement #7: Add command usage tracking and a /stats command
#
# PSEUDOCODE
# 1) In Bot.__init__ (bot.py), create a dictionary to count command usage.
#    Example idea: self.command_usage = {}
#
# 2) In Bot.poll() (bot.py), after a valid command is detected:
#    - command_name = parsed command text
#    - Increase count for this command_name
#      If command_name is new, start it at 0, then add 1
#
# 3) Keep existing command dispatch logic:
#    - Find handler from self.commands
#    - Call handler.handle(message, self)
#
# 4) In this file, implement /stats command handler:
#    - Read bot.command_usage
#    - If empty, reply "No command usage yet."
#    - Otherwise build text lines like:
#      /start: 5
#      /ping: 3
#    - Send the final text with bot.reply(...)
#
# 5) (Optional) Sort results by highest usage first for readability.
#
# 6) (Optional) Track unknown commands too, if desired, in a separate counter.
