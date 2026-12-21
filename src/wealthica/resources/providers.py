"""
Providers Resource.

Providers represent financial institutions and brokerages
that users can connect to through Wealthica.
"""

from typing import Any, Dict, List, Optional

from wealthica.exceptions import WealthicaValidationError
from wealthica.resources.base import BaseResource


class Providers(BaseResource):
    """
    Providers API resource.

    This resource allows you to retrieve information about supported
    financial providers (banks, brokerages, etc.).

    Example:
        ```python
        # Get all providers
        providers = wealthica.providers.get_list()

        # Get a specific provider
        provider = wealthica.providers.get_one("questrade")
        ```
    """

    def get_list(self, unpublished: Optional[bool] = None) -> List[Dict[str, Any]]:
        """
        Get the list of all supported providers.

        Args:
            unpublished: False returns only published providers, True only unpublished
                ones. Both are returned by default.

        Returns:
            List of provider objects.

        Example:
            ```python
            providers = wealthica.providers.get_list(unpublished=False)
            for provider in providers:
                print(f"{provider['type']}: {provider['name']}")
            ```
        """
        params: Dict[str, Any] = {"format": "array"}
        if unpublished is not None:
            # httpx sends "true" or "false"; the API ignores any other spelling
            params["unpublished"] = unpublished

        return self._get("/providers", params=params)

    def get_one(self, provider_id: str) -> Dict[str, Any]:
        """
        Get a specific provider by its type.

        Args:
            provider_id: The provider's `type` (e.g., "questrade", "wealthsimple").

        Returns:
            Provider object.

        Raises:
            WealthicaValidationError: If provider_id is invalid.
            WealthicaNotFoundError: If provider is not found.

        Example:
            ```python
            provider = wealthica.providers.get_one("questrade")
            print(f"{provider['name']} uses OAuth: {provider.get('oauth', False)}")
            ```
        """
        if not provider_id or not isinstance(provider_id, str):
            raise WealthicaValidationError("Please provide a valid provider ID.")

        return self._get(f"/providers/{provider_id}")
