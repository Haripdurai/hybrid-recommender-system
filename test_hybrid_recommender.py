"""
Unit tests for the Hybrid Recommender System
"""

import unittest
from hybrid_recommender import HybridRecommenderSystem


class TestHybridRecommenderSystem(unittest.TestCase):
    """Test suite for the HybridRecommenderSystem class."""
    
    def setUp(self):
        """Initialize system for each test."""
        self.recommender = HybridRecommenderSystem()
        self.recommender.build_graph()
        self.recommender.set_user_heard_songs("Alice", {"Beatles_Song1", "Miles_Song1"})
    
    def test_graph_initialization(self):
        """Test that graph is properly initialized."""
        self.assertEqual(self.recommender.graph.number_of_nodes(), 9)
        self.assertGreater(self.recommender.graph.number_of_edges(), 0)
    
    def test_artist_genres_assigned(self):
        """Test that all artists have genre attributes."""
        artists = ["BeatlesArtist", "ArianaArtist", "MilesArtist", "QueeenArtist", "BilliArtist"]
        for artist in artists:
            genre = self.recommender.get_artist_genre(artist)
            self.assertIn(genre, self.recommender.GENRES)
    
    def test_get_user_friends(self):
        """Test retrieving user's friends."""
        alice_friends = self.recommender.get_user_friends("Alice")
        self.assertIsInstance(alice_friends, set)
        self.assertGreater(len(alice_friends), 0)
    
    def test_get_artist_likers(self):
        """Test retrieving users who like an artist."""
        likers = self.recommender.get_artist_likers("BeatlesArtist")
        self.assertIsInstance(likers, set)
        self.assertGreater(len(likers), 0)
    
    def test_get_songs_by_artist(self):
        """Test retrieving songs for an artist."""
        songs = self.recommender.get_songs_by_artist("BeatlesArtist")
        self.assertEqual(len(songs), 3)
        self.assertTrue(all("Beatles_Song" in song for song in songs))
    
    def test_most_listened_artist_exists(self):
        """Test getting user's most listened artist."""
        artist = self.recommender.get_user_most_listened_artist("Alice")
        self.assertIsNotNone(artist)
        self.assertIn(artist, self.recommender.user_listening_history["Alice"])
    
    def test_hybrid_recommendation_returns_string_or_none(self):
        """Test that recommendation query returns string or None."""
        result = self.recommender.hybrid_recommendation_query("Alice")
        self.assertTrue(isinstance(result, (str, type(None))))
    
    def test_visualization_generation(self):
        """Test that visualization can be generated without errors."""
        try:
            self.recommender.visualize_graph("test_graph.png")
            import os
            self.assertTrue(os.path.exists("test_graph.png"))
            os.remove("test_graph.png")
        except Exception as e:
            self.fail(f"Visualization generation failed: {e}")
    
    def test_graph_structure(self):
        """Test graph has proper node types."""
        user_nodes = sum(1 for node, attr in self.recommender.graph.nodes(data=True)
                        if attr.get("node_type") == "user")
        artist_nodes = sum(1 for node, attr in self.recommender.graph.nodes(data=True)
                          if attr.get("node_type") == "artist")
        
        self.assertEqual(user_nodes, 4)
        self.assertEqual(artist_nodes, 5)
    
    def test_edge_relationships(self):
        """Test that edges have proper relationship types."""
        edge_types = set()
        for u, v, data in self.recommender.graph.edges(data=True):
            edge_types.add(data.get("relationship"))
        
        self.assertIn("friend", edge_types)
        self.assertIn("likes", edge_types)


if __name__ == "__main__":
    unittest.main()
