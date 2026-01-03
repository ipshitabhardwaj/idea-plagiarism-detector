# -*- coding: utf-8 -*-
import numpy as np
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA
import plotly.graph_objects as go
from datetime import datetime

class StoryPredictor:
    def __init__(self):
        pass
    
    def predict_popularity_patterns(self, text_features):
        """
        Predict potential popularity based on features
        In real project, train on actual popularity data
        """
        # Features: word_count, sentiment_variance, genre_scores, uniqueness_score
        features = np.array([
            text_features.get('word_count', 0),
            text_features.get('sentiment_variance', 0),
            text_features.get('uniqueness_score', 0),
            len(text_features.get('characters', [])),
            len(text_features.get('plot_points', []))
        ]).reshape(1, -1)
        
        # Simple heuristic model (replace with trained model)
        popularity_score = (
            min(text_features.get('word_count', 0) / 50000, 1) * 0.3 +
            text_features.get('uniqueness_score', 0) * 0.4 +
            len(text_features.get('plot_points', [])) / 20 * 0.3
        )
        
        return {
            'popularity_score': float(popularity_score),
            'predicted_rating': 1 + popularity_score * 4,  # 1-5 star
            'virality_potential': 'high' if popularity_score > 0.7 else 'medium' if popularity_score > 0.4 else 'low'
        }
    
    def cluster_similar_stories(self, stories_embeddings, n_clusters=5):
        """Cluster stories into similarity groups"""
        # Reduce dimensions for visualization
        pca = PCA(n_components=2)
        reduced = pca.fit_transform(stories_embeddings)
        
        # Cluster
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        clusters = kmeans.fit_predict(reduced)
        
        return {
            'clusters': clusters,
            'reduced_embeddings': reduced,
            'cluster_centers': kmeans.cluster_centers_
        }
    
    def generate_recommendations(self, story_id, all_stories, top_n=3):
        """Generate story recommendations based on similarity"""
        # Collaborative filtering style recommendations
        # In real project, use matrix factorization or neural networks
        
        recommendations = []
        
        # Simple similarity-based (replace with neural recommender)
        for other_id, other_story in all_stories.items():
            if other_id != story_id:
                similarity = self.calculate_story_similarity(
                    all_stories[story_id],
                    other_story
                )
                
                if similarity > 0.3:  # Threshold
                    recommendations.append({
                        'story_id': other_id,
                        'name': other_story['name'],
                        'similarity': similarity,
                        'reason': self.explain_recommendation(all_stories[story_id], other_story)
                    })
        
        recommendations.sort(key=lambda x: x['similarity'], reverse=True)
        return recommendations[:top_n]
    
    def calculate_story_similarity(self, story1, story2):
        """Advanced similarity calculation"""
        # Combine multiple similarity metrics
        similarities = []
        
        # Theme similarity
        themes1 = set(story1.get('themes', []))
        themes2 = set(story2.get('themes', []))
        theme_sim = len(themes1.intersection(themes2)) / len(themes1.union(themes2)) if themes1.union(themes2) else 0
        
        # Character archetype similarity
        chars1 = set(story1.get('character_archetypes', []))
        chars2 = set(story2.get('character_archetypes', []))
        char_sim = len(chars1.intersection(chars2)) / len(chars1.union(chars2)) if chars1.union(chars2) else 0
        
        # Plot structure similarity (simplified)
        plot1 = story1.get('plot_structure', {})
        plot2 = story2.get('plot_structure', {})
        
        # Compare key plot points
        key_points = ['conflict_intro', 'climax', 'resolution']
        plot_sim = sum(1 for point in key_points if point in plot1 and point in plot2) / len(key_points)
        
        # Weighted combination
        total_similarity = (theme_sim * 0.4 + char_sim * 0.3 + plot_sim * 0.3)
        return total_similarity
    
    def explain_recommendation(self, story1, story2):
        """Generate human-readable explanation for recommendation"""
        common_themes = set(story1.get('themes', [])).intersection(set(story2.get('themes', [])))
        common_archetypes = set(story1.get('character_archetypes', [])).intersection(set(story2.get('character_archetypes', [])))
        
        reasons = []
        if common_themes:
            reasons.append(f"Shared themes: {', '.join(list(common_themes)[:3])}")
        if common_archetypes:
            reasons.append(f"Similar characters: {', '.join(list(common_archetypes)[:2])}")
        if story1.get('genre') == story2.get('genre'):
            reasons.append(f"Same genre: {story1.get('genre')}")
        
        return "; ".join(reasons) if reasons else "Similar writing style and structure"
    
    def create_visualization(self, stories_data):
        """Create interactive visualization of story relationships"""
        fig = go.Figure()
        
        # Add scatter points for stories
        for cluster_id in np.unique(stories_data['clusters']):
            cluster_mask = stories_data['clusters'] == cluster_id
            fig.add_trace(go.Scatter(
                x=stories_data['reduced_embeddings'][cluster_mask, 0],
                y=stories_data['reduced_embeddings'][cluster_mask, 1],
                mode='markers',
                name=f'Cluster {cluster_id}',
                marker=dict(size=10)
            ))
        
        # Add cluster centers
        fig.add_trace(go.Scatter(
            x=stories_data['cluster_centers'][:, 0],
            y=stories_data['cluster_centers'][:, 1],
            mode='markers',
            name='Centers',
            marker=dict(size=15, symbol='x', color='black')
        ))
        
        fig.update_layout(
            title='Story Clustering Visualization',
            xaxis_title='PCA Component 1',
            yaxis_title='PCA Component 2'
        )
        
        return fig