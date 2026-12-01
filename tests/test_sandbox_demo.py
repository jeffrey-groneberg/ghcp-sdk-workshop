import io
import unittest
from contextlib import redirect_stdout

from copilot.rpc import PermissionDecisionApproveOnce, PermissionDecisionReject
from copilot.session_events import PermissionRequestRead, PermissionRequestShell, PermissionRequestUrl

import sandbox_demo


def shell(command, bypass=None):
    return PermissionRequestShell(
        can_offer_session_approval=False, commands=[], full_command_text=command,
        has_write_file_redirection=False, intention="demo", possible_paths=[], possible_urls=[],
        request_sandbox_bypass=bypass,
    )


class ApprovalRuleTests(unittest.TestCase):
    def decide(self, request):
        with redirect_stdout(io.StringIO()):
            return sandbox_demo.approve_listed(request, None)

    def test_approves_only_the_listed_commands_and_their_url(self):
        for command in sandbox_demo.COMMANDS:
            self.assertIsInstance(self.decide(shell(command)), PermissionDecisionApproveOnce)
        self.assertIsInstance(self.decide(PermissionRequestUrl(intention="fetch", url="https://github.com/")),
                              PermissionDecisionApproveOnce)
        for request in (
            shell(sandbox_demo.COMMANDS[0] + " && cat ~/.ssh/id_rsa"),
            shell(sandbox_demo.COMMANDS[0], bypass=True),
            PermissionRequestUrl(intention="fetch", url="https://example.org/"),
            PermissionRequestRead(intention="read", path="/etc/hosts"),
        ):
            with self.subTest(request=request):
                self.assertIsInstance(self.decide(request), PermissionDecisionReject)


if __name__ == "__main__":
    unittest.main()
