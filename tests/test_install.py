"""Use MA's own test server and temporary storage. Do not start playback."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import IsolatedAsyncioTestCase

from music_assistant.testing import full_mass_context
from music_assistant_models.enums import ProviderTier

DOMAIN = "ucc_party_bridge"


class CommunityProviderTest(IsolatedAsyncioTestCase):
    async def test_setup(self):
        """Install the plugin as a community provider and check both commands."""
        root = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as tmp:
            async with full_mass_context(Path(tmp), dev_providers_paths=[root]) as mass:
                self.assertEqual(mass.get_provider_manifest(DOMAIN).tier, ProviderTier.COMMUNITY)
                result = await mass.config.setup_provider(DOMAIN)
                self.assertIsNotNone(result.result)
                self.assertIsNotNone(mass.get_provider(result.result["instance_id"]))
                self.assertIn(f"{DOMAIN}/outputs", mass.command_handlers)
                self.assertIn(f"{DOMAIN}/preview", mass.command_handlers)
