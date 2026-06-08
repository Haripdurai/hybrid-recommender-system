# Hybrid Recommender System - Value Challenge 🎵

A sophisticated graph-based recommendation system that combines network theory with intelligent genre-matching algorithms.

## Challenge Overview

This implementation addresses the "Value" challenge by building a **hybrid recommender system** that:
1. **Enriches the graph** with genre attributes on artist nodes
2. **Implements complex hybrid logic** combining multiple recommendation criteria
3. **Visualizes relationships** with genre-based node coloring

---

## 🏗️ Architecture

### Graph Structure

The system builds a knowledge graph with two types of nodes:

**User Nodes:** Alice, Bob, Charlie, Diana
- Represent users in the social network
- Connected via "friend" relationships

**Artist Nodes:** BeatlesArtist, ArianaArtist, MilesArtist, QueeenArtist, BilliArtist
- Enhanced with `genre` attribute (randomly assigned: Pop, Rock, or Jazz)
- Connected to users via "likes" relationships

### Edge Types

| Relationship | Type | Purpose |
|---|---|---|
| `friend` | Undirected | Social network connections |
| `likes` | Directed | User→Artist preference |

---

## 🎯 Core Features

### 1. Enriched Graph with Genre Attributes

```python
# Artists are instantiated with random genre assignments
for artist in ["BeatlesArtist", "ArianaArtist", "MilesArtist", "QueeenArtist", "BilliArtist"]:
    genre = random.choice(["Pop", "Rock", "Jazz"])
    graph.add_node(artist, node_type="artist", genre=genre)
```

**Example Output:**
```
🎵 Artist Genres:
   • BeatlesArtist: Jazz
   • ArianaArtist: Rock
   • MilesArtist: Jazz
   • QueeenArtist: Rock
   • BilliArtist: Pop
```

### 2. Hybrid Recommendation Query

The recommendation engine combines **four criteria**:

```
Recommend a song to {user} that:
✓ Has NOT been heard by the user
✓ IS liked by at least one friend
✓ Matches the genre of the user's most-listened artist
```

**Algorithm Flow:**

1. **Identify User Preference**: Find user's most-listened-to artist and extract its genre
2. **Map Social Network**: Retrieve all friends of the user
3. **Aggregate Friend Preferences**: Collect all artists liked by those friends
4. **Filter by Genre**: Keep only artists matching the user's preferred genre
5. **Select Unheard Song**: Recommend first unheard song from filtered artists

**Example Query Result:**
```
📍 Processing recommendation for Alice:
  ℹ Alice's most listened artist: MilesArtist (Genre: Jazz)
  ℹ Alice has heard 3 songs
  ℹ Alice has 2 friends: {'Bob', 'Charlie'}
    → Friend Bob likes: {'QueeenArtist', 'BeatlesArtist'}
    → Friend Charlie likes: {'ArianaArtist', 'BeatlesArtist'}
  ℹ Artists matching Jazz genre: ['BeatlesArtist']
  ✓ Found unheard song by BeatlesArtist: Beatles_Song3
  ✅ RECOMMENDATION: Beatles_Song3
```

### 3. Advanced Visualization

The Matplotlib visualization includes:

- **Genre-Based Node Coloring**:
  - 🔴 Pop artists: Red (#FF6B6B)
  - 🔵 Rock artists: Blue (#4169E1)
  - 🟢 Jazz artists: Green (#2ECC71)
  - ⚫ User nodes: Gray (#808080)

- **Edge Differentiation**:
  - Solid edges: Friend relationships
  - Dashed edges: Like relationships

- **Layout**: Spring-based positioning for natural clustering
- **Scalability**: Node sizes reflect degree (popularity)
- **Legend**: Comprehensive legend showing all relationship types and genres

---

## 📊 Data Flow

```
┌─────────────────────────────────────────┐
│   Initialize Graph & Build Network      │
│  - Add 4 Users (Alice, Bob, etc.)       │
│  - Add 5 Artists with genres            │
│  - Define friend & like relationships   │
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│   Execute Hybrid Query for Each User    │
│  1. Get preferred genre from history    │
│  2. Map friend network                  │
│  3. Filter artists by genre             │
│  4. Select unheard song                 │
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│   Generate Visualization                │
│  - Spring layout positioning            │
│  - Genre-based node coloring            │
│  - Relationship-based edge styling      │
│  - Save as PNG (300 DPI)                │
└─────────────────────────────────────────┘
```

---

## 🚀 Usage

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Running the System

```bash
python hybrid_recommender.py
```

### Expected Output

The system will:
1. Build the enriched graph (9 nodes, 14 edges)
2. Display artist genres
3. Execute hybrid queries for all users
4. Generate visualization file: `hybrid_recommender_graph.png`

---

## 📁 Project Structure

```
hybrid-recommender-system/
├── hybrid_recommender.py          # Main implementation
├── requirements.txt               # Dependencies
├── hybrid_recommender_graph.png   # Generated visualization
└── README.md                      # This file
```

---

## 🔧 Key Methods

### Graph Building
```python
build_graph()
```
Creates users, artists (with genres), and relationships

### Recommendation Engine
```python
hybrid_recommendation_query(user: str) -> Optional[str]
```
Returns a recommended song matching all criteria

### Utility Methods
```python
get_user_most_listened_artist(user)      # Preferred artist
get_artist_genre(artist)                 # Genre lookup
get_user_friends(user)                   # Social connections
get_artist_likers(artist)                # Artist popularity
get_songs_by_artist(artist)              # Available songs
```

### Visualization
```python
visualize_graph(filename)
```
Generates publication-quality graph visualization

---

## 💡 Key Design Decisions

| Decision | Rationale |
|---|---|
| **NetworkX** | Industry-standard graph library with built-in layout algorithms |
| **Spring Layout** | Natural clustering of related nodes |
| **Random Genre Assignment** | Simulates real-world variety in artist preferences |
| **Vibe Code Approach** | Clear, human-readable algorithm combining multiple criteria |
| **Multi-user Queries** | Demonstrates scalability across all users |
| **Publication-Quality Graphics** | 300 DPI PNG for presentation and analysis |

---

## 🎓 Learning Outcomes

This implementation demonstrates:
- **Graph Theory**: Building complex networks with typed nodes and edges
- **Recommendation Systems**: Combining multiple signals (social, preference, genre)
- **Algorithm Design**: Multi-step filtering and matching logic
- **Data Visualization**: Advanced matplotlib techniques with legends and styling
- **Software Engineering**: Clean architecture with utility methods and type hints

---

## 🔮 Future Enhancements

Potential extensions:
1. **Collaborative Filtering**: Weight recommendations by friend listening similarity
2. **Temporal Analysis**: Factor in recency of listening history
3. **Genre Clustering**: Use clustering to discover sub-genres
4. **User Embeddings**: Apply graph neural networks for learned preferences
5. **A/B Testing**: Evaluate recommendation quality with real users

---

## 📚 Dependencies

- **networkx==3.2**: Graph algorithms and data structures
- **matplotlib==3.8.0**: Publication-quality visualization
- **numpy==1.24.3**: Numerical computations

---

## ✅ Completion Status

- ✅ **Enrich the Graph**: Artist nodes include randomly-assigned genres (Pop, Rock, Jazz)
- ✅ **Complex Logic**: Hybrid recommendation combines 4 criteria (unheard, liked-by-friend, genre-match, preference)
- ✅ **Visualization**: Genre-based node coloring with comprehensive legend and styling

**Challenge Completed Successfully! 🎉**

---

*Generated: December 2, 2025*
