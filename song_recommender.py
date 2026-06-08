"""
Pure Song-Based Hybrid Recommender System
Theme: Direct song recommendations based on genre preferences and social networks
"""

import networkx as nx
import matplotlib.pyplot as plt
import random
from typing import List, Set, Dict, Optional, Tuple
from collections import defaultdict


class SongBasedRecommenderSystem:
    """
    A song-centric recommender system that recommends songs directly
    without intermediate artist nodes in the graph structure.
    Songs are directly connected to users via 'likes' relationships.
    """
    
    GENRES = ["Pop", "Rock", "Jazz"]
    
    def __init__(self):
        """Initialize the song-based recommender system."""
        self.graph = nx.Graph()
        self.user_listening_history = defaultdict(set)  # user -> {song_ids}
        self.user_heard_songs = defaultdict(set)        # user -> {song_ids}
        self.song_info = {}                             # song_id -> {genre, artist}
        
    def build_graph(self):
        """
        Build a song-centric graph with users and songs (no artist nodes).
        
        Graph structure:
        - User nodes: Alice, Bob, Charlie, Diana
        - Song nodes with genre attributes
        - Direct relationships: user -> song (likes)
        - Friend relationships: user -> user
        """
        # Add user nodes
        users = ["Alice", "Bob", "Charlie", "Diana"]
        for user in users:
            self.graph.add_node(user, node_type="user")
        
        # Define songs with explicit genres
        songs_data = [
            # Pop songs
            ("Pop_Song1", "Pop", "Ariana"),
            ("Pop_Song2", "Pop", "Billie"),
            ("Pop_Song3", "Pop", "Taylor"),
            ("Pop_Song4", "Pop", "Dua"),
            
            # Rock songs
            ("Rock_Song1", "Rock", "Beatles"),
            ("Rock_Song2", "Rock", "Queen"),
            ("Rock_Song3", "Rock", "Led Zeppelin"),
            ("Rock_Song4", "Rock", "The Who"),
            
            # Jazz songs
            ("Jazz_Song1", "Jazz", "Miles Davis"),
            ("Jazz_Song2", "Jazz", "Coltrane"),
            ("Jazz_Song3", "Jazz", "Billie Holiday"),
            ("Jazz_Song4", "Jazz", "Monk"),
        ]
        
        # Add song nodes with genre attributes
        for song_id, genre, artist in songs_data:
            self.graph.add_node(song_id, node_type="song", genre=genre, artist=artist)
            self.song_info[song_id] = {"genre": genre, "artist": artist}
        
        # Add friend relationships (user to user)
        friend_connections = [
            ("Alice", "Bob"),
            ("Alice", "Charlie"),
            ("Bob", "Charlie"),
            ("Charlie", "Diana"),
            ("Bob", "Diana"),
        ]
        for user1, user2 in friend_connections:
            self.graph.add_edge(user1, user2, relationship="friend")
        
        # Add "likes" relationships (user directly to song, no artist intermediary)
        likes_connections = [
            ("Alice", "Rock_Song1"),      # Alice likes rock songs
            ("Alice", "Rock_Song2"),
            ("Alice", "Jazz_Song1"),
            ("Bob", "Rock_Song1"),         # Bob also likes rock
            ("Bob", "Rock_Song3"),
            ("Bob", "Rock_Song4"),
            ("Charlie", "Pop_Song1"),      # Charlie prefers pop
            ("Charlie", "Pop_Song2"),
            ("Charlie", "Jazz_Song2"),
            ("Diana", "Pop_Song3"),        # Diana likes pop
            ("Diana", "Jazz_Song3"),
            ("Diana", "Rock_Song2"),
        ]
        
        for user, song in likes_connections:
            self.graph.add_edge(user, song, relationship="likes")
            self.user_listening_history[user].add(song)
        
        return self.graph
    
    def set_user_heard_songs(self, user: str, songs: Set[str]):
        """Record which songs a user has already heard."""
        self.user_heard_songs[user] = songs.copy()
    
    def get_song_genre(self, song: str) -> Optional[str]:
        """Get the genre of a song."""
        if song in self.song_info:
            return self.song_info[song]["genre"]
        return None
    
    def get_song_artist(self, song: str) -> Optional[str]:
        """Get the artist of a song."""
        if song in self.song_info:
            return self.song_info[song]["artist"]
        return None
    
    def get_user_friends(self, user: str) -> Set[str]:
        """Get all friends of a user."""
        friends = set()
        for neighbor in self.graph.neighbors(user):
            edge_data = self.graph.get_edge_data(user, neighbor)
            if edge_data.get("relationship") == "friend":
                friends.add(neighbor)
        return friends
    
    def get_user_liked_songs(self, user: str) -> Set[str]:
        """Get all songs liked by a user."""
        return self.user_listening_history.get(user, set()).copy()
    
    def get_song_likers(self, song: str) -> Set[str]:
        """Get all users who like a particular song."""
        likers = set()
        for neighbor in self.graph.neighbors(song):
            edge_data = self.graph.get_edge_data(song, neighbor)
            if edge_data.get("relationship") == "likes":
                likers.add(neighbor)
        return likers
    
    def get_user_preferred_genres(self, user: str) -> Dict[str, int]:
        """
        Get genre preferences for a user based on their listening history.
        Returns a dict of {genre: count}.
        """
        genre_counts = defaultdict(int)
        for song in self.user_listening_history.get(user, set()):
            genre = self.get_song_genre(song)
            if genre:
                genre_counts[genre] += 1
        return dict(genre_counts)
    
    def hybrid_recommendation_query(self, user: str) -> Optional[Tuple[str, str, str]]:
        """
        Vibe code: Hybrid song recommendation logic
        
        "Recommend a song to {user} that she hasn't heard, which is liked by a friend,
        AND matches one of her preferred genres"
        
        Returns: Tuple of (song_id, genre, recommending_friend) or None
        """
        # Step 1: Get user's genre preferences
        user_preferred_genres = self.get_user_preferred_genres(user)
        if not user_preferred_genres:
            print(f"  ✗ {user} has no listening history")
            return None
        
        print(f"  ℹ {user}'s genre preferences: {user_preferred_genres}")
        
        # Step 2: Get all songs heard by the user
        heard_songs = self.user_heard_songs.get(user, set())
        print(f"  ℹ {user} has heard {len(heard_songs)} songs")
        
        # Step 3: Find friends of the user
        friends = self.get_user_friends(user)
        print(f"  ℹ {user} has {len(friends)} friends: {friends}")
        
        if not friends:
            print(f"  ✗ {user} has no friends")
            return None
        
        # Step 4: Collect songs liked by friends
        friend_liked_songs = set()
        for friend in friends:
            friend_songs = self.get_user_liked_songs(friend)
            friend_liked_songs.update(friend_songs)
            print(f"    → Friend {friend} likes: {sorted(friend_songs)}")
        
        print(f"  ℹ Total unique songs liked by friends: {len(friend_liked_songs)}")
        
        # Step 5: Filter songs by:
        #   a) Not heard by user
        #   b) Genre matches user's preferences
        candidate_songs = []
        for song in friend_liked_songs:
            if song not in heard_songs:
                song_genre = self.get_song_genre(song)
                if song_genre in user_preferred_genres:
                    candidate_songs.append(song)
        
        print(f"  ℹ Found {len(candidate_songs)} songs matching genre preferences")
        
        if not candidate_songs:
            print(f"  ✗ No songs matching genre preferences")
            return None
        
        # Step 6: Find which friend likes the recommended song
        recommended_song = candidate_songs[0]
        song_genre = self.get_song_genre(recommended_song)
        song_artist = self.get_song_artist(recommended_song)
        song_likers = self.get_song_likers(recommended_song)
        recommending_friend = next((f for f in friends if f in song_likers), list(friends)[0])
        
        print(f"  ✓ Found unheard song: {recommended_song} (Genre: {song_genre}, Artist: {song_artist})")
        print(f"    Liked by friend: {recommending_friend}")
        
        return (recommended_song, song_genre, recommending_friend)
    
    def visualize_graph(self, filename="song_recommender_graph.png"):
        """
        Generate a detailed Matplotlib visualization with songs colored by genre.
        
        Visualization features:
        - Song nodes colored by genre (Pop=red, Rock=blue, Jazz=green)
        - User nodes in gray
        - Edge colors based on relationship type (friend=gray, likes=orange)
        - Node sizes scaled by type (users larger, songs smaller)
        - Labels showing song names and artist info
        - Comprehensive legend
        """
        fig, ax = plt.subplots(figsize=(20, 16))
        
        # Define colors for genres
        genre_colors = {
            "Pop": "#FF6B6B",      # Red
            "Rock": "#4169E1",     # Blue
            "Jazz": "#2ECC71",     # Green
        }
        
        # Separate nodes by type
        user_nodes = [node for node, attr in self.graph.nodes(data=True) 
                     if attr.get("node_type") == "user"]
        song_nodes = [node for node, attr in self.graph.nodes(data=True) 
                     if attr.get("node_type") == "song"]
        
        # Generate layout using spring algorithm
        pos = nx.spring_layout(self.graph, k=3, iterations=50, seed=42)
        
        # Draw edges with different styles based on relationship
        friend_edges = [(u, v) for u, v, data in self.graph.edges(data=True)
                       if data.get("relationship") == "friend"]
        likes_edges = [(u, v) for u, v, data in self.graph.edges(data=True)
                      if data.get("relationship") == "likes"]
        
        # Draw friend edges (user-to-user)
        nx.draw_networkx_edges(self.graph, pos, edgelist=friend_edges, 
                              width=3, edge_color="#CCCCCC", style="solid",
                              ax=ax, alpha=0.7)
        
        # Draw likes edges (user-to-song)
        nx.draw_networkx_edges(self.graph, pos, edgelist=likes_edges,
                              width=2, edge_color="#FFA500", style="dashed",
                              ax=ax, alpha=0.5)
        
        # Draw user nodes (gray, circular, largest)
        nx.draw_networkx_nodes(self.graph, pos, nodelist=user_nodes,
                              node_color="#808080", node_size=2000,
                              ax=ax, node_shape="o", edgecolors="black", 
                              linewidths=2.5, alpha=0.9)
        
        # Draw song nodes colored by genre (triangles, medium size)
        for genre in self.GENRES:
            genre_songs = [node for node in song_nodes
                         if self.graph.nodes[node].get("genre") == genre]
            if genre_songs:
                nx.draw_networkx_nodes(self.graph, pos, nodelist=genre_songs,
                                      node_color=genre_colors[genre],
                                      node_size=800, ax=ax, node_shape="^",
                                      edgecolors="black", linewidths=1.2, 
                                      alpha=0.85, label=f"Song ({genre})")
        
        # Draw user labels (larger, bold)
        user_labels = {n: n for n in user_nodes}
        nx.draw_networkx_labels(self.graph, pos, labels=user_labels,
                               font_size=12, font_weight="bold", ax=ax)
        
        # Draw song labels with artist info (smaller)
        song_labels = {}
        for song in song_nodes:
            artist = self.get_song_artist(song)
            # Create shorter label
            song_labels[song] = f"{song}\n({artist})"
        
        nx.draw_networkx_labels(self.graph, pos, labels=song_labels,
                               font_size=7, ax=ax, font_color="black")
        
        # Create custom legend
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#808080', 
                   markersize=14, label='User', markeredgecolor='black', markeredgewidth=2),
            Line2D([0], [0], marker='^', color='w', markerfacecolor='#FF6B6B', 
                   markersize=11, label='Song (Pop)', markeredgecolor='black', markeredgewidth=1.2),
            Line2D([0], [0], marker='^', color='w', markerfacecolor='#4169E1', 
                   markersize=11, label='Song (Rock)', markeredgecolor='black', markeredgewidth=1.2),
            Line2D([0], [0], marker='^', color='w', markerfacecolor='#2ECC71', 
                   markersize=11, label='Song (Jazz)', markeredgecolor='black', markeredgewidth=1.2),
            Line2D([0], [0], color='#CCCCCC', linewidth=3, label='Friend'),
            Line2D([0], [0], color='#FFA500', linewidth=2, linestyle='--', label='Likes'),
        ]
        
        ax.legend(handles=legend_elements, loc="upper left", fontsize=11, 
                 framealpha=0.97, edgecolor='black', fancybox=True, shadow=True)
        
        # Configure plot
        ax.set_title("Song-Based Hybrid Recommender System - Genre-Colored Visualization", 
                    fontsize=20, fontweight="bold", pad=20)
        ax.axis("off")
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches="tight")
        print(f"\n📊 Detailed song-based visualization saved to {filename}")
        return fig


def main():
    """Run the song-based hybrid recommender system demonstration."""
    print("=" * 75)
    print("SONG-BASED HYBRID RECOMMENDER SYSTEM - Direct Genre Matching")
    print("=" * 75)
    
    # Initialize system and build song-centric graph
    print("\n1️⃣  BUILDING SONG-CENTRIC GRAPH")
    print("-" * 75)
    recommender = SongBasedRecommenderSystem()
    recommender.build_graph()
    
    # Display graph statistics
    print(f"\n✓ Graph built with {recommender.graph.number_of_nodes()} nodes "
          f"and {recommender.graph.number_of_edges()} edges")
    
    # Show song distribution by genre
    print("\n🎵 Songs in Catalog:")
    for genre in recommender.GENRES:
        genre_songs = [node for node in recommender.graph.nodes()
                      if recommender.graph.nodes[node].get("genre") == genre]
        print(f"   {genre}: {len(genre_songs)} songs")
        for song in sorted(genre_songs):
            artist = recommender.get_song_artist(song)
            print(f"      • {song} ({artist})")
    
    # Set up heard songs for users
    print("\n2️⃣  SETTING UP USER LISTENING HISTORY")
    print("-" * 75)
    recommender.set_user_heard_songs("Alice", {"Rock_Song1", "Rock_Song3", "Jazz_Song1"})
    recommender.set_user_heard_songs("Bob", {"Rock_Song1", "Rock_Song4"})
    recommender.set_user_heard_songs("Charlie", {"Pop_Song1", "Pop_Song2", "Jazz_Song2"})
    recommender.set_user_heard_songs("Diana", {"Pop_Song3", "Jazz_Song3", "Rock_Song2"})
    print("✓ User listening history configured")
    
    # Execute hybrid recommendation queries
    print("\n3️⃣  HYBRID SONG RECOMMENDATION QUERIES")
    print("-" * 75)
    print("\n🔍 Query: Recommend a song to each user that matches their genre preferences")
    print("   and is liked by a friend\n")
    
    recommendations = {}
    for user in ["Alice", "Bob", "Charlie", "Diana"]:
        print(f"\n📍 Processing recommendation for {user}:")
        result = recommender.hybrid_recommendation_query(user)
        if result:
            song, genre, friend = result
            recommendations[user] = song
            print(f"  ✅ RECOMMENDATION: {song}")
        else:
            print(f"  ⚠️  No suitable recommendation found")
    
    # Display summary
    print("\n" + "=" * 75)
    print("📊 RECOMMENDATION SUMMARY")
    print("=" * 75)
    for user, song in recommendations.items():
        genre = recommender.get_song_genre(song)
        artist = recommender.get_song_artist(song)
        print(f"  {user:10} → {song:15} | Genre: {genre:6} | Artist: {artist}")
    
    # Generate visualization
    print("\n4️⃣  GENERATING VISUALIZATION")
    print("-" * 75)
    recommender.visualize_graph("song_recommender_graph.png")
    
    print("\n" + "=" * 75)
    print("✓ Song-Based Recommender System Complete!")
    print("=" * 75)


if __name__ == "__main__":
    main()
