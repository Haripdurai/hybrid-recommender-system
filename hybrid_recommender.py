"""
Hybrid Recommender System: Graph Theory & Value Challenge
Theme: Combines graph theory with intelligent recommendation logic
"""

import networkx as nx
import matplotlib.pyplot as plt
import random
from typing import List, Set, Dict, Optional, Tuple
from collections import defaultdict


class HybridRecommenderSystem:
    """
    A hybrid recommender system that combines graph-based friend networks
    with artist genre preferences and listening history.
    """
    
    GENRES = ["Pop", "Rock", "Jazz"]
    
    def __init__(self):
        """Initialize the graph-based recommender system."""
        self.graph = nx.Graph()
        self.user_listening_history = defaultdict(set)
        self.user_heard_songs = defaultdict(set)
        self.song_genres = {}  # Maps song_id to genre
        
    def build_graph(self):
        """
        Build an enriched graph with users, artists, and genre attributes.
        
        Graph structure:
        - User nodes: Alice, Bob, Charlie, Diana
        - Artist nodes with MULTIPLE genres (e.g., BeatlesArtist: Rock & Jazz)
        - Song nodes with individual genres
        - Genre attributes: assigned to both artists and songs
        """
        # Add user nodes
        users = ["Alice", "Bob", "Charlie", "Diana"]
        for user in users:
            self.graph.add_node(user, node_type="user")
        
        # Add artist nodes with MULTIPLE genres
        # Most artists have 1 genre, but BeatlesArtist has multiple genres!
        artist_genres_map = {
            "BeatlesArtist": ["Rock", "Jazz"],      # Multiple genres!
            "ArianaArtist": ["Pop"],
            "MilesArtist": ["Jazz"],
            "QueeenArtist": ["Rock"],
            "BilliArtist": ["Pop"]
        }
        artists = list(artist_genres_map.keys())
        for artist in artists:
            genres = artist_genres_map[artist]
            self.graph.add_node(artist, node_type="artist", genres=genres)
        
        # Add friend relationships (undirected edges between users)
        friend_connections = [
            ("Alice", "Bob"),
            ("Alice", "Charlie"),
            ("Bob", "Charlie"),
            ("Charlie", "Diana"),
            ("Bob", "Diana"),
        ]
        for user1, user2 in friend_connections:
            self.graph.add_edge(user1, user2, relationship="friend")
        
        # Add "likes" relationships (users -> artists)
        # Each user has a listening history with multiple artists
        likes_connections = [
            ("Alice", "BeatlesArtist"),      # Alice likes Beatles (Rock)
            ("Alice", "MilesArtist"),         # Alice likes Miles Davis (Jazz)
            ("Bob", "BeatlesArtist"),         # Bob likes Beatles
            ("Bob", "QueeenArtist"),          # Bob likes Queen (Rock)
            ("Charlie", "ArianaArtist"),      # Charlie likes Ariana (Pop)
            ("Charlie", "BeatlesArtist"),     # Charlie likes Beatles
            ("Diana", "ArianaArtist"),        # Diana likes Ariana
            ("Diana", "MilesArtist"),         # Diana likes Miles Davis
            ("Diana", "BilliArtist"),         # Diana likes Billie (Pop)
        ]
        for user, artist in likes_connections:
            self.graph.add_edge(user, artist, relationship="likes")
            self.user_listening_history[user].add(artist)
        
        return self.graph
    
    def set_user_heard_songs(self, user: str, songs: Set[str]):
        """Record which songs a user has already heard."""
        self.user_heard_songs[user] = songs.copy()
    
    def get_artist_genres(self, artist: str) -> Optional[List[str]]:
        """Get all genres of an artist (can be multiple)."""
        if self.graph.has_node(artist):
            return self.graph.nodes[artist].get("genres")
        return None
    
    def get_song_genre(self, song: str) -> Optional[str]:
        """Get the genre of a specific song."""
        return self.song_genres.get(song)
    
    def get_user_most_listened_artist(self, user: str) -> Optional[str]:
        """
        Get the artist the user has listened to most.
        In this implementation, we return the first artist from listening history.
        """
        if user in self.user_listening_history:
            listened_artists = self.user_listening_history[user]
            if listened_artists:
                # Return the first artist (in a real system, this would be weighted)
                return list(listened_artists)[0]
        return None
    
    def get_user_friends(self, user: str) -> Set[str]:
        """Get all friends of a user."""
        friends = set()
        for neighbor in self.graph.neighbors(user):
            edge_data = self.graph.get_edge_data(user, neighbor)
            if edge_data.get("relationship") == "friend":
                friends.add(neighbor)
        return friends
    
    def get_artist_likers(self, artist: str) -> Set[str]:
        """Get all users who like a particular artist."""
        likers = set()
        for neighbor in self.graph.neighbors(artist):
            edge_data = self.graph.get_edge_data(artist, neighbor)
            if edge_data.get("relationship") == "likes":
                likers.add(neighbor)
        return likers
    
    def get_songs_by_artist(self, artist: str) -> Set[str]:
        """
        Get available songs by an artist.
        Each song has its own genre, which may differ from others by the same artist.
        For artists with multiple genres, songs are distributed across those genres.
        """
        # Generate 3 songs per artist with different genres
        artist_short = artist.replace("Artist", "")
        artist_genres = self.get_artist_genres(artist) or self.GENRES
        
        songs = set()
        for i in range(1, 4):
            song_id = f"{artist_short}_Song{i}"
            # Assign genre from artist's genres (distributing across them)
            song_genre = artist_genres[i % len(artist_genres)] if artist_genres else random.choice(self.GENRES)
            self.song_genres[song_id] = song_genre
            songs.add(song_id)
        
        return songs
    
    def hybrid_recommendation_query(self, user: str) -> Optional[str]:
        """
        Vibe code: Hybrid recommendation logic (Enhanced with song-level genres)
        
        "Recommend a song to {user} that she hasn't heard, which is liked by a friend,
        AND matches one of the genres of her most listened-to artist"
        
        Returns: A recommended song or None if no match found
        """
        # Step 1: Get user's most listened-to artist and its genres
        most_listened_artist = self.get_user_most_listened_artist(user)
        if not most_listened_artist:
            print(f"  ✗ {user} has no listening history")
            return None
        
        user_preferred_genres = self.get_artist_genres(most_listened_artist)
        print(f"  ℹ {user}'s most listened artist: {most_listened_artist} (Genres: {user_preferred_genres})")
        
        # Step 2: Get all songs heard by the user
        heard_songs = self.user_heard_songs.get(user, set())
        print(f"  ℹ {user} has heard {len(heard_songs)} songs")
        
        # Step 3: Find friends of the user
        friends = self.get_user_friends(user)
        print(f"  ℹ {user} has {len(friends)} friends: {friends}")
        
        if not friends:
            print(f"  ✗ {user} has no friends")
            return None
        
        # Step 4: Collect artists liked by friends
        friend_liked_artists = set()
        for friend in friends:
            friend_artists = self.user_listening_history.get(friend, set())
            friend_liked_artists.update(friend_artists)
            print(f"    → Friend {friend} likes: {friend_artists}")
        
        print(f"  ℹ Artists liked by friends: {friend_liked_artists}")
        
        # Step 5: Get candidate songs from friend-liked artists with matching genres
        candidate_songs = []
        for artist in friend_liked_artists:
            songs = self.get_songs_by_artist(artist)
            for song in songs:
                if song not in heard_songs:
                    song_genre = self.get_song_genre(song)
                    # Check if song's genre matches any of user's preferred genres
                    if song_genre in user_preferred_genres:
                        candidate_songs.append((song, artist, song_genre))
        
        print(f"  ℹ Found {len(candidate_songs)} songs matching preferred genres {user_preferred_genres}")
        
        if not candidate_songs:
            print(f"  ✗ No songs matching genres {user_preferred_genres}")
            return None
        
        # Step 6: Select and return the first candidate song
        recommended_song, recommending_artist, song_genre = candidate_songs[0]
        print(f"  ✓ Found unheard song by {recommending_artist}: {recommended_song} (Genre: {song_genre})")
        
        return recommended_song
    
    def visualize_graph(self, filename="hybrid_recommender_graph.png", include_songs=True):
        """
        Generate a complex Matplotlib visualization with nodes colored by genre.
        
        Visualization features:
        - Artist nodes colored by primary genre (Pop=red, Rock=blue, Jazz=green)
        - Song nodes colored by their individual genre
        - User nodes in gray
        - Edge colors based on relationship type (friend=gray, likes=orange)
        - Node size scaled by type (users largest, then artists, then songs)
        - Comprehensive legend and title
        
        Args:
            filename: Output file path
            include_songs: Whether to include song nodes in visualization
        """
        if include_songs:
            self._visualize_with_songs(filename)
        else:
            self._visualize_without_songs(filename)
    
    def _add_song_nodes_to_graph(self):
        """Add song nodes to the graph for visualization."""
        # Temporarily add song nodes for visualization
        for artist in ["BeatlesArtist", "ArianaArtist", "MilesArtist", "QueeenArtist", "BilliArtist"]:
            songs = self.get_songs_by_artist(artist)
            for song in songs:
                if not self.graph.has_node(song):
                    song_genre = self.get_song_genre(song)
                    self.graph.add_node(song, node_type="song", genre=song_genre)
                    # Add edge from artist to song
                    self.graph.add_edge(artist, song, relationship="produces")
    
    def _visualize_with_songs(self, filename):
        """Visualization with song nodes included."""
        # Create a copy to avoid modifying original graph
        viz_graph = self.graph.copy()
        
        # Add song nodes
        for artist in ["BeatlesArtist", "ArianaArtist", "MilesArtist", "QueeenArtist", "BilliArtist"]:
            songs = self.get_songs_by_artist(artist)
            for song in songs:
                if not viz_graph.has_node(song):
                    song_genre = self.get_song_genre(song)
                    viz_graph.add_node(song, node_type="song", genre=song_genre)
                    viz_graph.add_edge(artist, song, relationship="produces")
        
        fig, ax = plt.subplots(figsize=(18, 14))
        
        # Define colors for genres and node types
        genre_colors = {
            "Pop": "#FF6B6B",      # Red
            "Rock": "#4169E1",     # Blue
            "Jazz": "#2ECC71",     # Green
        }
        
        # Separate nodes by type
        user_nodes = [node for node, attr in viz_graph.nodes(data=True) 
                     if attr.get("node_type") == "user"]
        artist_nodes = [node for node, attr in viz_graph.nodes(data=True) 
                       if attr.get("node_type") == "artist"]
        song_nodes = [node for node, attr in viz_graph.nodes(data=True) 
                     if attr.get("node_type") == "song"]
        
        # Generate layout using spring algorithm
        pos = nx.spring_layout(viz_graph, k=3, iterations=50, seed=42)
        
        # Draw edges with different styles based on relationship
        friend_edges = [(u, v) for u, v, data in viz_graph.edges(data=True)
                       if data.get("relationship") == "friend"]
        likes_edges = [(u, v) for u, v, data in viz_graph.edges(data=True)
                      if data.get("relationship") == "likes"]
        produces_edges = [(u, v) for u, v, data in viz_graph.edges(data=True)
                         if data.get("relationship") == "produces"]
        
        # Draw friend edges
        nx.draw_networkx_edges(viz_graph, pos, edgelist=friend_edges, 
                              width=2.5, edge_color="#CCCCCC", style="solid",
                              ax=ax, alpha=0.6)
        # Draw likes edges
        nx.draw_networkx_edges(viz_graph, pos, edgelist=likes_edges,
                              width=1.5, edge_color="#FFA500", style="dashed",
                              ax=ax, alpha=0.6)
        # Draw produces edges (artist -> song)
        nx.draw_networkx_edges(viz_graph, pos, edgelist=produces_edges,
                              width=1, edge_color="#9370DB", style="dotted",
                              ax=ax, alpha=0.4)
        
        # Draw user nodes (gray, largest)
        nx.draw_networkx_nodes(viz_graph, pos, nodelist=user_nodes,
                              node_color="#808080", node_size=1500,
                              ax=ax, node_shape="o", edgecolors="black", linewidths=2)
        
        # Draw artist nodes colored by primary genre (medium size)
        for genre in self.GENRES:
            genre_artists = [node for node in artist_nodes
                           if genre in (viz_graph.nodes[node].get("genres") or [])]
            if genre_artists:
                nx.draw_networkx_nodes(viz_graph, pos, nodelist=genre_artists,
                                      node_color=genre_colors[genre],
                                      node_size=1200, ax=ax, node_shape="s", 
                                      edgecolors="black", linewidths=1.5)
        
        # Draw song nodes colored by their genre (smaller size)
        for genre in self.GENRES:
            genre_songs = [node for node in song_nodes
                         if viz_graph.nodes[node].get("genre") == genre]
            if genre_songs:
                nx.draw_networkx_nodes(viz_graph, pos, nodelist=genre_songs,
                                      node_color=genre_colors[genre],
                                      node_size=300, ax=ax, node_shape="^",
                                      edgecolors="black", linewidths=0.8, alpha=0.8)
        
        # Draw labels
        # User labels (larger)
        nx.draw_networkx_labels(viz_graph, pos, labels={n: n for n in user_nodes},
                               font_size=10, font_weight="bold", ax=ax)
        # Artist labels
        nx.draw_networkx_labels(viz_graph, pos, labels={n: n for n in artist_nodes},
                               font_size=8, font_weight="bold", ax=ax)
        # Song labels (smaller)
        nx.draw_networkx_labels(viz_graph, pos, labels={n: n for n in song_nodes},
                               font_size=6, ax=ax)
        
        # Create custom legend
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#808080', 
                   markersize=12, label='User', markeredgecolor='black', markeredgewidth=2),
            Line2D([0], [0], marker='s', color='w', markerfacecolor='#FF6B6B', 
                   markersize=10, label='Artist (Pop)', markeredgecolor='black', markeredgewidth=1.5),
            Line2D([0], [0], marker='s', color='w', markerfacecolor='#4169E1', 
                   markersize=10, label='Artist (Rock)', markeredgecolor='black', markeredgewidth=1.5),
            Line2D([0], [0], marker='s', color='w', markerfacecolor='#2ECC71', 
                   markersize=10, label='Artist (Jazz)', markeredgecolor='black', markeredgewidth=1.5),
            Line2D([0], [0], marker='^', color='w', markerfacecolor='#FF6B6B', 
                   markersize=8, label='Song (Pop)', markeredgecolor='black', markeredgewidth=0.8),
            Line2D([0], [0], marker='^', color='w', markerfacecolor='#4169E1', 
                   markersize=8, label='Song (Rock)', markeredgecolor='black', markeredgewidth=0.8),
            Line2D([0], [0], marker='^', color='w', markerfacecolor='#2ECC71', 
                   markersize=8, label='Song (Jazz)', markeredgecolor='black', markeredgewidth=0.8),
            Line2D([0], [0], color='#CCCCCC', linewidth=2.5, label='Friend'),
            Line2D([0], [0], color='#FFA500', linewidth=1.5, linestyle='--', label='Likes'),
            Line2D([0], [0], color='#9370DB', linewidth=1, linestyle=':', label='Produces'),
        ]
        
        ax.legend(handles=legend_elements, loc="upper left", fontsize=9, 
                 framealpha=0.95, edgecolor='black', fancybox=True, shadow=True)
        
        # Configure plot
        ax.set_title("Hybrid Recommender System - Genre-Enriched Graph with Songs", 
                    fontsize=18, fontweight="bold", pad=20)
        ax.axis("off")
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches="tight")
        print(f"\n📊 Detailed visualization (with songs) saved to {filename}")
        return fig
    
    def _visualize_without_songs(self, filename):
        """Original visualization without song nodes."""
        fig, ax = plt.subplots(figsize=(14, 10))
        
        # Define colors for genres and node types
        genre_colors = {
            "Pop": "#FF6B6B",      # Red
            "Rock": "#4169E1",     # Blue
            "Jazz": "#2ECC71",     # Green
            None: "#808080"        # Gray for non-artists
        }
        
        # Separate nodes by type
        user_nodes = [node for node, attr in self.graph.nodes(data=True) 
                     if attr.get("node_type") == "user"]
        artist_nodes = [node for node, attr in self.graph.nodes(data=True) 
                       if attr.get("node_type") == "artist"]
        
        # Generate layout using spring algorithm
        pos = nx.spring_layout(self.graph, k=2, iterations=50, seed=42)
        
        # Draw edges with different styles based on relationship
        friend_edges = [(u, v) for u, v, data in self.graph.edges(data=True)
                       if data.get("relationship") == "friend"]
        likes_edges = [(u, v) for u, v, data in self.graph.edges(data=True)
                      if data.get("relationship") == "likes"]
        
        nx.draw_networkx_edges(self.graph, pos, edgelist=friend_edges, 
                              width=2, edge_color="#CCCCCC", style="solid",
                              ax=ax, label="Friend")
        nx.draw_networkx_edges(self.graph, pos, edgelist=likes_edges,
                              width=1.5, edge_color="#FFA500", style="dashed",
                              ax=ax, label="Likes")
        
        # Draw user nodes (gray)
        nx.draw_networkx_nodes(self.graph, pos, nodelist=user_nodes,
                              node_color="#808080", node_size=1000,
                              ax=ax, label="User")
        
        # Draw artist nodes colored by primary genre (first genre if multiple)
        for genre in self.GENRES:
            genre_artists = [node for node in artist_nodes
                           if genre in (self.graph.nodes[node].get("genres") or [])]
            if genre_artists:
                nx.draw_networkx_nodes(self.graph, pos, nodelist=genre_artists,
                                      node_color=genre_colors[genre],
                                      node_size=1200, ax=ax, label=f"Artist ({genre})")
        
        # Draw labels
        nx.draw_networkx_labels(self.graph, pos, font_size=9, font_weight="bold", ax=ax)
        
        # Configure plot
        ax.set_title("Hybrid Recommender System - Genre-Enriched Graph", 
                    fontsize=16, fontweight="bold", pad=20)
        ax.legend(scatterpoints=1, loc="upper left", fontsize=10, framealpha=0.9)
        ax.axis("off")
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches="tight")
        print(f"\n📊 Visualization saved to {filename}")
        return fig


def main():
    """Run the hybrid recommender system demonstration."""
    print("=" * 70)
    print("HYBRID RECOMMENDER SYSTEM - Value Challenge")
    print("=" * 70)
    
    # Initialize system and build enriched graph
    print("\n1️⃣  BUILDING ENRICHED GRAPH WITH GENRES")
    print("-" * 70)
    recommender = HybridRecommenderSystem()
    recommender.build_graph()
    
    # Display graph statistics
    print(f"\n✓ Graph built with {recommender.graph.number_of_nodes()} nodes "
          f"and {recommender.graph.number_of_edges()} edges")
    
    # Show artist genres
    print("\n🎵 Artist Genres:")
    for node in recommender.graph.nodes():
        if recommender.graph.nodes[node].get("node_type") == "artist":
            genres = recommender.graph.nodes[node].get("genres")
            print(f"   • {node}: {genres}")
    
    # Show songs with their individual genres
    print("\n🎵 Songs by Artist (with individual genres):")
    for artist in ["BeatlesArtist", "ArianaArtist", "MilesArtist", "QueeenArtist", "BilliArtist"]:
        songs = recommender.get_songs_by_artist(artist)
        for song in sorted(songs):
            song_genre = recommender.get_song_genre(song)
            print(f"   • {song}: {song_genre}")
    
    # Set up heard songs for users
    print("\n2️⃣  SETTING UP USER LISTENING HISTORY")
    print("-" * 70)
    recommender.set_user_heard_songs("Alice", {"Beatles_Song1", "Miles_Song1", "Miles_Song2"})
    recommender.set_user_heard_songs("Bob", {"Beatles_Song1", "Beatles_Song2"})
    recommender.set_user_heard_songs("Charlie", {"Ariana_Song1", "Beatles_Song1"})
    recommender.set_user_heard_songs("Diana", {"Ariana_Song1", "Miles_Song1"})
    
    # Execute hybrid recommendation queries
    print("\n3️⃣  HYBRID RECOMMENDATION QUERY")
    print("-" * 70)
    print("\n🔍 Query: Recommend a song to Alice that she hasn't heard,")
    print("   which is liked by a friend, AND matches her preferred genre\n")
    
    for user in ["Alice", "Bob", "Charlie", "Diana"]:
        print(f"\n📍 Processing recommendation for {user}:")
        recommended = recommender.hybrid_recommendation_query(user)
        if recommended:
            print(f"  ✅ RECOMMENDATION: {recommended}")
        else:
            print(f"  ⚠️  No suitable recommendation found")
    
    # Generate visualization
    print("\n4️⃣  GENERATING VISUALIZATION")
    print("-" * 70)
    recommender.visualize_graph("hybrid_recommender_graph_with_songs.png", include_songs=True)
    recommender.visualize_graph("hybrid_recommender_graph_artists_only.png", include_songs=False)
    
    print("\n" + "=" * 70)
    print("✓ Hybrid Recommender System Complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
