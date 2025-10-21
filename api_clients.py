"""
API clients for external services (OpenAI and Unsplash)
"""

import requests
import logging
from typing import Optional, Dict
import openai

logger = logging.getLogger(__name__)


class OpenAIClient:
    """Client for OpenAI API to generate destination facts"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        openai.api_key = api_key
    
    def generate_destination_fact(self, destination: str, avoid_facts: list = None) -> Optional[str]:
        """
        Generate an interesting fact about a destination
        
        Args:
            destination: The destination name
            avoid_facts: List of previously used facts to avoid repetition
            
        Returns:
            A fact string or None if generation fails
        """
        try:
            prompt = f"""Generate one interesting, engaging fact about {destination} for travelers.
The fact should be:
- Unique and fascinating
- Related to culture, history, food, nature, or local customs
- About 1-2 sentences long
- Engaging and exciting for travelers

Just provide the fact directly, no introduction or extra text."""

            if avoid_facts and len(avoid_facts) > 0:
                recent_facts = avoid_facts[-5:]  # Look at last 5 facts
                prompt += f"\n\nAvoid repeating these previously mentioned topics: {', '.join(recent_facts[:100] for _ in range(min(3, len(recent_facts))))}"
            
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a knowledgeable travel guide who shares fascinating facts about destinations around the world."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,
                temperature=0.9  # Higher temperature for more variety
            )
            
            fact = response.choices[0].message.content.strip()
            logger.info(f"Generated fact for {destination}")
            return fact
            
        except Exception as e:
            logger.error(f"Error generating fact: {e}")
            return None


class UnsplashClient:
    """Client for Unsplash API to fetch destination images"""
    
    def __init__(self, access_key: str):
        self.access_key = access_key
        self.base_url = "https://api.unsplash.com"
    
    def get_destination_image(self, destination: str, used_image_ids: list = None) -> Optional[Dict]:
        """
        Get a random image for a destination
        
        Args:
            destination: The destination name
            used_image_ids: List of image IDs that have already been used
            
        Returns:
            Dict with 'url', 'id', and 'photographer' or None if fetch fails
        """
        try:
            # Search for images related to the destination
            headers = {
                'Authorization': f'Client-ID {self.access_key}'
            }
            
            params = {
                'query': destination,
                'orientation': 'landscape',
                'per_page': 30  # Get multiple results to have variety
            }
            
            response = requests.get(
                f"{self.base_url}/search/photos",
                headers=headers,
                params=params,
                timeout=10
            )
            
            if response.status_code != 200:
                logger.error(f"Unsplash API error: {response.status_code}")
                return None
            
            data = response.json()
            results = data.get('results', [])
            
            if not results:
                logger.warning(f"No images found for {destination}")
                return None
            
            # Filter out already used images
            if used_image_ids:
                results = [img for img in results if img['id'] not in used_image_ids]
            
            if not results:
                # If all images have been used, reset and use any image
                logger.info(f"All images used for {destination}, cycling back")
                results = data.get('results', [])
            
            # Get a random image from the results
            import random
            image = random.choice(results)
            
            return {
                'url': image['urls']['regular'],
                'id': image['id'],
                'photographer': image['user']['name'],
                'photographer_url': image['user']['links']['html']
            }
            
        except Exception as e:
            logger.error(f"Error fetching image: {e}")
            return None
    
    def download_image(self, image_url: str) -> Optional[bytes]:
        """
        Download image from URL
        
        Args:
            image_url: URL of the image
            
        Returns:
            Image bytes or None if download fails
        """
        try:
            response = requests.get(image_url, timeout=10)
            if response.status_code == 200:
                return response.content
            return None
        except Exception as e:
            logger.error(f"Error downloading image: {e}")
            return None

