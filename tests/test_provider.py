import unittest

from telegram_bot_malibu import MALIBU_API_BASE, MALIBU_DEFAULT_MODEL, malibu_client_config


class TestMalibuProvider(unittest.TestCase):
    def test_config_builds(self) -> None:
        cfg = malibu_client_config(api_key="ml_test")
        self.assertEqual(cfg["base_url"], MALIBU_API_BASE)
        self.assertEqual(cfg["model"], MALIBU_DEFAULT_MODEL)

    def test_missing_key_raises(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            malibu_client_config(api_key="")
        self.assertIn("ref=ghtelegram", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
