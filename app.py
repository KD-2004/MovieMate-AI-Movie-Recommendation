import tkinter as tk
from tkinter import ttk, messagebox
import requests
from bs4 import BeautifulSoup
from PIL import Image, ImageTk, ImageOps
from io import BytesIO
import threading
import re
import webbrowser
from urllib.parse import quote

class ModernMovieRecommender:
    def __init__(self, root):
        self.root = root
        self.setup_ui()
        self.current_movies = []
        self.image_references = []  # Prevent garbage collection
        
    def setup_ui(self):
        """Setup modern AI-style interface"""
        self.root.title("🤖 AI Movie Finder Pro")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0f0f23')
        
        # Configure modern style
        self.setup_styles()
        
        # Main container
        main_container = ttk.Frame(self.root, style='Main.TFrame')
        main_container.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # Header with modern design
        self.create_header(main_container)
        
        # Search section
        self.create_search_section(main_container)
        
        # Results section
        self.create_results_section(main_container)
        
        # Status bar
        self.create_status_bar(main_container)
        
    def setup_styles(self):
        """Configure modern AI-inspired styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # AI-inspired color scheme
        bg_color = '#0f0f23'
        card_bg = '#1a1a3d'
        accent_color = '#00d4ff'
        secondary_accent = '#ff6b6b'
        text_color = '#ffffff'
        secondary_text = '#b0b0ff'
        
        style.configure('Main.TFrame', background=bg_color)
        style.configure('Header.TFrame', background=bg_color)
        style.configure('Card.TFrame', background=card_bg, relief='flat', borderwidth=0)
        style.configure('AccentCard.TFrame', background='#252550', relief='flat', borderwidth=2)
        
        # Configure labels
        style.configure('Title.TLabel', background=bg_color, foreground=accent_color,
                       font=('Segoe UI', 28, 'bold'))
        style.configure('Subtitle.TLabel', background=bg_color, foreground=secondary_text,
                       font=('Segoe UI', 12))
        style.configure('MovieTitle.TLabel', background=card_bg, foreground=text_color,
                       font=('Segoe UI', 18, 'bold'))
        style.configure('Meta.TLabel', background=card_bg, foreground=secondary_accent,
                       font=('Segoe UI', 11))
        style.configure('Desc.TLabel', background=card_bg, foreground=text_color,
                       font=('Segoe UI', 10))
        
        # Configure buttons
        style.configure('Accent.TButton', background=accent_color, foreground='#000000',
                       font=('Segoe UI', 12, 'bold'), borderwidth=0, focuscolor='none')
        style.map('Accent.TButton',
                 background=[('active', '#00b8e6'), ('pressed', '#0099cc')])
                
        style.configure('Trailer.TButton', background=secondary_accent, foreground='white',
                       font=('Segoe UI', 10, 'bold'), borderwidth=0)
        style.map('Trailer.TButton',
                 background=[('active', '#ff5252'), ('pressed', '#e53935')])
        
        # Configure entry
        style.configure('Modern.TEntry', fieldbackground='#2a2a4a', foreground=text_color,
                       borderwidth=1, relief='flat', insertcolor=accent_color)
        
    def create_header(self, parent):
        """Create modern header section"""
        header_frame = ttk.Frame(parent, style='Header.TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Main title with AI theme
        title_label = ttk.Label(header_frame, text="🎬 AI CINEMA EXPLORER", 
                               style='Title.TLabel')
        title_label.pack(pady=(0, 10))
        
        # Subtitle
        subtitle_label = ttk.Label(header_frame, 
                                  text="Intelligent Movie Discovery • Multiple Sources • Direct Trailers",
                                  style='Subtitle.TLabel')
        subtitle_label.pack()
        
        # Decorative line
        sep = ttk.Separator(header_frame, orient='horizontal')
        sep.pack(fill=tk.X, pady=(20, 0))
        
    def create_search_section(self, parent):
        """Create modern search section"""
        search_frame = ttk.Frame(parent, style='AccentCard.TFrame', padding=25)
        search_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Search label
        search_label = ttk.Label(search_frame, text="🔍 Discover Your Next Favorite Movie",
                                style='MovieTitle.TLabel')
        search_label.pack(anchor=tk.W, pady=(0, 20))
        
        # Search input area
        input_frame = ttk.Frame(search_frame, style='AccentCard.TFrame')
        input_frame.pack(fill=tk.X)
        
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(
            input_frame,
            textvariable=self.search_var,
            font=('Segoe UI', 13),
            width=60,
            style='Modern.TEntry'
        )
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 20))
        self.search_entry.bind('<Return>', lambda e: self.search_movies())
        self.search_entry.focus()
        
        self.search_btn = ttk.Button(
            input_frame,
            text="🚀 AI Search",
            command=self.search_movies,
            style='Accent.TButton'
        )
        self.search_btn.pack(side=tk.RIGHT)
        
        # Examples with better styling
        examples_frame = ttk.Frame(search_frame, style='AccentCard.TFrame')
        examples_frame.pack(fill=tk.X, pady=(20, 0))
        
        examples = [
            "💡 Try: 'sci-fi movies 2024', 'bollywood action', 'romantic comedies', 'horror thriller'",
            "🌟 Examples: 'Christopher Nolan films', 'anime movies', 'classic hollywood'"
        ]
        
        for example in examples:
            example_label = ttk.Label(examples_frame, text=example,
                                     style='Meta.TLabel')
            example_label.pack(anchor=tk.W, pady=3)
        
    def create_results_section(self, parent):
        """Create results display section"""
        self.results_container = ttk.Frame(parent, style='Main.TFrame')
        self.results_container.pack(fill=tk.BOTH, expand=True)
        
    def create_status_bar(self, parent):
        """Create status bar"""
        self.status_var = tk.StringVar(value="🤖 Ready to explore movies - Enter your search above")
        status_label = ttk.Label(parent, textvariable=self.status_var,
                                style='Subtitle.TLabel')
        status_label.pack(pady=(20, 0))
        
    def search_movies(self):
        """Initiate movie search"""
        query = self.search_var.get().strip()
        if not query:
            messagebox.showinfo("Search Needed", 
                              "Please tell me what kind of movies you're looking for!")
            return
            
        self.search_btn.config(state='disabled')
        self.status_var.set("🔍 AI is scanning multiple sources...")
        self.clear_results()
        
        # Show loading animation
        self.show_loading()
        
        # Run search in background thread
        threading.Thread(target=self.perform_search, args=(query,), daemon=True).start()
        
    def show_loading(self):
        """Show modern loading animation"""
        self.clear_results()
        
        loading_frame = ttk.Frame(self.results_container, style='Main.TFrame')
        loading_frame.pack(expand=True, fill=tk.BOTH, pady=50)
        
        loading_label = ttk.Label(loading_frame, 
                                 text="🤖 AI is searching across multiple databases...\nThis may take a moment",
                                 style='Subtitle.TLabel', justify=tk.CENTER)
        loading_label.pack(expand=True)
        
        # Animated dots
        self.loading_dots = 0
        self.animate_loading(loading_label)
        
    def animate_loading(self, label):
        """Animate loading dots"""
        if hasattr(self, 'loading_dots'):
            dots = "." * (self.loading_dots % 4)
            label.config(text=f"🤖 AI is searching across multiple databases{dots}\nThis may take a moment")
            self.loading_dots += 1
            self.root.after(500, lambda: self.animate_loading(label))
        
    def perform_search(self, query):
        """Perform search across multiple sources"""
        try:
            movies = []
            
            # Search multiple sources
            sources = [
                self.scrape_imdb_movies,
                self.scrape_flixster_movies,
                self.scrape_rottentomatoes_movies
            ]
            
            for source in sources:
                try:
                    source_movies = source(query)
                    if source_movies:
                        movies.extend(source_movies)
                        # Limit to avoid too many results
                        if len(movies) >= 8:
                            movies = movies[:8]
                            break
                except Exception as e:
                    print(f"Source error: {e}")
                    continue
            
            self.root.after(0, self.display_results, movies)
            self.status_var.set(f"✅ Found {len(movies)} movies across multiple sources")
            
        except Exception as e:
            self.root.after(0, lambda: self.show_error(f"Search error: {str(e)}"))
            self.status_var.set("❌ Search failed - Please try again")
        finally:
            self.root.after(0, lambda: self.search_btn.config(state='normal'))
            if hasattr(self, 'loading_dots'):
                del self.loading_dots

    def scrape_imdb_movies(self, query):
        """Scrape movie data from IMDb"""
        movies = []
        try:
            search_url = f"https://www.imdb.com/find?q={quote(query)}&s=tt&ttype=ft"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(search_url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find movie items
            items = soup.find_all('li', class_='ipc-metadata-list-summary-item')
            
            for item in items[:4]:
                movie = self.extract_imdb_data(item)
                if movie and movie.get('title'):
                    movies.append(movie)
                    
        except Exception as e:
            print(f"IMDb scraping error: {e}")
            
        return movies

    def extract_imdb_data(self, item):
        """Extract movie data from IMDb item"""
        try:
            movie = {}
            
            # Extract title
            title_elem = item.find('a', class_='ipc-metadata-list-summary-item__t')
            if title_elem:
                movie['title'] = title_elem.text.strip()
            
            # Extract year
            year_match = re.search(r'\((\d{4})\)', item.text)
            if year_match:
                movie['year'] = year_match.group(1)
            
            # Extract poster
            img_elem = item.find('img')
            if img_elem:
                poster_url = img_elem.get('loadlate') or img_elem.get('src')
                if poster_url:
                    movie['poster_url'] = poster_url
            
            # Extract description from tooltip or other element
            desc_elem = item.find('div', class_='ipc-metadata-list-summary-item__c')
            if desc_elem:
                movie['description'] = desc_elem.text.strip()[:200] + "..."
            else:
                movie['description'] = "Description not available"
            
            # Get YouTube trailer URL
            if movie.get('title'):
                trailer_url = self.get_youtube_trailer_url(movie['title'], movie.get('year', ''))
                movie['trailer_url'] = trailer_url
            
            movie['source'] = 'IMDb'
            
            return movie
            
        except Exception as e:
            print(f"IMDb extraction error: {e}")
            return None

    def scrape_flixster_movies(self, query):
        """Scrape movie data from Flixster alternatives"""
        movies = []
        try:
            # Using The Movie Database as alternative
            search_url = f"https://www.themoviedb.org/search?query={quote(query)}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(search_url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find movie cards
            cards = soup.find_all('div', class_='card')
            
            for card in cards[:3]:
                movie = self.extract_tmdb_data(card)
                if movie and movie.get('title'):
                    movies.append(movie)
                    
        except Exception as e:
            print(f"Flixster/TMDB scraping error: {e}")
            
        return movies

    def scrape_rottentomatoes_movies(self, query):
        """Scrape movie data from Rotten Tomatoes"""
        movies = []
        try:
            search_url = f"https://www.rottentomatoes.com/search?search={quote(query)}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(search_url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find search result items
            items = soup.find_all('search-page-media-row')
            
            for item in items[:3]:
                movie = self.extract_rt_data(item)
                if movie and movie.get('title'):
                    movies.append(movie)
                    
        except Exception as e:
            print(f"Rotten Tomatoes scraping error: {e}")
            
        return movies

    def extract_tmdb_data(self, card):
        """Extract movie data from TMDB card"""
        try:
            movie = {}
            
            title_elem = card.find('h2') or card.find(['h1', 'h3', 'h4'])
            if title_elem:
                movie['title'] = title_elem.text.strip()
            
            # Extract poster
            img_elem = card.find('img')
            if img_elem and img_elem.get('src'):
                movie['poster_url'] = img_elem['src']
                if movie['poster_url'].startswith('//'):
                    movie['poster_url'] = 'https:' + movie['poster_url']
            
            movie['description'] = "Movie information from database"
            movie['source'] = 'Movie Database'
            
            # Get trailer
            if movie.get('title'):
                movie['trailer_url'] = self.get_youtube_trailer_url(movie['title'], "")
            
            return movie
            
        except Exception as e:
            print(f"TMDB extraction error: {e}")
            return None

    def extract_rt_data(self, item):
        """Extract movie data from Rotten Tomatoes"""
        try:
            movie = {}
            
            title_elem = item.find('a', slot='title')
            if title_elem:
                movie['title'] = title_elem.text.strip()
            
            year_elem = item.find('span', slot='releaseYear')
            if year_elem:
                movie['year'] = year_elem.text.strip().strip('()')
            
            movie['description'] = "Rotten Tomatoes movie data"
            movie['source'] = 'Rotten Tomatoes'
            
            # Get trailer
            if movie.get('title'):
                movie['trailer_url'] = self.get_youtube_trailer_url(movie['title'], movie.get('year', ''))
            
            return movie
            
        except Exception as e:
            print(f"RT extraction error: {e}")
            return None

    def get_youtube_trailer_url(self, title, year):
        """Generate YouTube search URL for trailer:cite[6]"""
        search_query = f"{title} {year} official trailer"
        encoded_query = quote(search_query)
        return f"https://www.youtube.com/results?search_query={encoded_query}"

    def fetch_poster_image(self, url):
        """Fetch and process poster image with error handling"""
        if not url:
            return None
            
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=15)
            if response.status_code == 200:
                image_data = response.content
                image = Image.open(BytesIO(image_data))
                image = ImageOps.fit(image, (180, 270), method=Image.LANCZOS)
                return ImageTk.PhotoImage(image)
        except Exception as e:
            print(f"Image fetch error: {e}")
            
        return None

    def clear_results(self):
        """Clear previous results safely"""
        for widget in self.results_container.winfo_children():
            widget.destroy()
        self.current_movies = []
        self.image_references = []

    def show_error(self, message):
        """Show error message"""
        self.clear_results()
        
        error_frame = ttk.Frame(self.results_container, style='Main.TFrame')
        error_frame.pack(expand=True, fill=tk.BOTH, pady=50)
        
        error_label = ttk.Label(error_frame, 
                               text=f"❌ {message}\n\nTry different keywords or check your connection.",
                               style='Subtitle.TLabel', justify=tk.CENTER,
                               foreground='#ff6b6b')
        error_label.pack(expand=True)

    def display_results(self, movies):
        """Display movie results in modern layout"""
        self.clear_results()
        self.current_movies = movies
        
        if not movies:
            self.show_no_results()
            return
        
        # Create scrollable container
        container = ttk.Frame(self.results_container, style='Main.TFrame')
        container.pack(fill=tk.BOTH, expand=True)
        
        canvas = tk.Canvas(container, bg='#0f0f23', highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient=tk.VERTICAL, command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas, style='Main.TFrame')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create grid layout
        self.create_movie_grid(scrollable_frame, movies)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_movie_grid(self, parent, movies):
        """Create responsive grid layout for movies"""
        # Configure grid columns
        for i in range(3):  # 3 columns
            parent.columnconfigure(i, weight=1)
        
        # Display movies in grid
        for i, movie in enumerate(movies):
            row = i // 3
            col = i % 3
            self.create_movie_card(parent, movie, row, col)

    def create_movie_card(self, parent, movie, row, col):
        """Create modern movie card"""
        card_frame = ttk.Frame(parent, style='Card.TFrame', padding=20)
        card_frame.grid(row=row, column=col, padx=15, pady=15, sticky='nsew')
        card_frame.columnconfigure(1, weight=1)
        
        # Poster section
        poster_frame = ttk.Frame(card_frame, style='Card.TFrame', width=180, height=270)
        poster_frame.grid(row=0, column=0, rowspan=3, padx=(0, 20), sticky='ns')
        poster_frame.grid_propagate(False)
        
        poster_label = ttk.Label(poster_frame, text="🎬\nLoading...", 
                               style='Meta.TLabel', justify=tk.CENTER)
        poster_label.pack(expand=True, fill=tk.BOTH)
        
        # Load poster in background thread
        if movie.get('poster_url'):
            threading.Thread(
                target=self.load_poster_thread,
                args=(movie['poster_url'], poster_label),
                daemon=True
            ).start()
        else:
            poster_label.config(text="🎬\nNo Poster")
        
        # Details section
        details_frame = ttk.Frame(card_frame, style='Card.TFrame')
        details_frame.grid(row=0, column=1, sticky='nsew')
        details_frame.columnconfigure(0, weight=1)
        
        # Title and year
        title = movie.get('title', 'Unknown Movie')
        year = f"({movie['year']})" if movie.get('year') else ""
        
        title_label = ttk.Label(details_frame, text=title, style='MovieTitle.TLabel')
        title_label.grid(row=0, column=0, sticky='w', pady=(0, 5))
        
        if year:
            year_label = ttk.Label(details_frame, text=year, style='Meta.TLabel')
            year_label.grid(row=1, column=0, sticky='w', pady=(0, 10))
        
        # Source
        source_label = ttk.Label(details_frame, text=f"📡 Source: {movie.get('source', 'Unknown')}",
                               style='Meta.TLabel')
        source_label.grid(row=2, column=0, sticky='w', pady=(0, 10))
        
        # Description
        desc = movie.get('description', '')
        if desc:
            if len(desc) > 150:
                desc = desc[:150] + "..."
            desc_label = ttk.Label(details_frame, text=desc, style='Desc.TLabel',
                                 wraplength=300, justify=tk.LEFT)
            desc_label.grid(row=3, column=0, sticky='w', pady=(0, 15))
        
        # Trailer button
        if movie.get('trailer_url'):
            trailer_btn = ttk.Button(
                details_frame,
                text="🎥 Watch Trailer",
                command=lambda url=movie['trailer_url']: self.open_trailer(url),
                style='Trailer.TButton'
            )
            trailer_btn.grid(row=4, column=0, sticky='w', pady=(10, 0))

    def load_poster_thread(self, image_url, label):
        """Load poster in background thread"""
        photo = self.fetch_poster_image(image_url)
        if photo:
            # Store reference and update UI safely
            self.image_references.append(photo)
            self.root.after(0, self.update_poster, label, photo)
        else:
            self.root.after(0, lambda: label.config(text="🎬\nNo Image"))

    def update_poster(self, label, photo):
        """Safely update poster image in main thread"""
        try:
            label.configure(image=photo, text="")
        except tk.TclError:
            # Widget destroyed, ignore error
            pass

    def open_trailer(self, url):
        """Open trailer in web browser:cite[6]"""
        webbrowser.open(url)

    def show_no_results(self):
        """Show no results message"""
        no_results_frame = ttk.Frame(self.results_container, style='Main.TFrame')
        no_results_frame.pack(expand=True, fill=tk.BOTH, pady=50)
        
        no_results_label = ttk.Label(
            no_results_frame,
            text="🎬 No movies found!\n\nTry these examples:\n• 'Action movies 2024'\n• 'Bollywood drama films'\n• 'Sci-fi adventure'\n• 'Romantic comedy'",
            style='Subtitle.TLabel',
            justify=tk.CENTER
        )
        no_results_label.pack(expand=True)

def main():
    """Main application entry point"""
    root = tk.Tk()
    app = ModernMovieRecommender(root)
    
    # Center window on screen
    root.update_idletasks()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    window_width = 1400
    window_height = 900
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()
