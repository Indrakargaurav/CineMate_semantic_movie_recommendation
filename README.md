# CineMate - A Semantic Movie Recommendation System

CineMate is a modern movie recommendation system that combines semantic analysis with traditional content-based filtering to provide personalized movie suggestions. The application features a React frontend with TMDb API integration and a Flask backend powered by sentence transformers for intelligent movie recommendations.

## 🎬 Features

- Semantic-based movie recommendations using NLP
- Real-time movie search with auto-suggestions
- Detailed movie information including trailers
- Browse movies by categories:
  - Trending Now
  - Top Rated
  - Now Playing
  - Genre-specific sections
- Responsive modern UI with dark theme
- TMDb API integration for comprehensive movie data

## 🛠️ Tech Stack

### Frontend
- React
- React Router DOM
- Tailwind CSS
- Axios
- Lucide React (icons)
- Vite (build tool)

### Backend
- Flask
- Flask-CORS
- Sentence Transformers
- scikit-learn
- NumPy
- Pandas

## 📦 Installation

### Backend Setup
```bash
cd Movie/Movie
pip install -r requirements.txt
python app.py
```

### Frontend Setup
```bash
cd Movie/Movie/Client
npm install
npm run dev
```

## 💻 Usage

1. Start the Flask backend server (default: http://localhost:5000)
2. Launch the React frontend application (default: http://localhost:5173)
3. Browse movies or use the search functionality to find specific titles
4. Click on movie cards to view detailed information
5. Use the recommender page to get semantically similar movie suggestions

## 🔑 Environment Variables

Create a `.env` file in the Client directory:

```env
VITE_TMDB_API_KEY=your_tmdb_api_key_here
```

## 🌟 Key Components

- **Semantic Recommendation Engine**: Uses sentence transformers to analyze movie metadata and find similar content
- **Movie Search**: Real-time search with suggestions powered by TMDb API
- **Responsive UI**: Modern interface with smooth transitions and hover effects
- **Movie Details**: Comprehensive movie information including trailers, ratings, and descriptions

## 📝 API Endpoints

### Backend API
- `GET /`: Health check endpoint
- `POST /api/recommend`: Get movie recommendations

### Frontend Routes
- `/`: Home page with movie categories
- `/search`: Search results page
- `/movie/:id`: Movie details page
- `/recommender`: Movie recommendation page

## 📄 License

MIT License

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙋‍♂️ Authors

- Gaurav
- Abhijeet

## 🌟 Acknowledgments

- [TMDb API](https://www.themoviedb.org/documentation/api) for movie data
- [Sentence Transformers](https://www.sbert.net/) for semantic analysis
