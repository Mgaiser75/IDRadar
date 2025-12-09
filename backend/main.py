from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import topicid_engine
import youtube_scraper
import amazon_scraper
import reddit_scraper
import google_scraper
import scoring
import keywords
import competitor
import templates

app = FastAPI(title="TopicID Ultra Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/topicid/all")
def all_endpoint(query: str):
    return topicid_engine.run_full_analysis(query)

@app.get("/api/topicid/youtube")
def yt_endpoint(query: str):
    return youtube_scraper.search_youtube(query)

@app.get("/api/topicid/amazon")
def amazon_endpoint(query: str):
    return amazon_scraper.search_amazon(query)

@app.get("/api/topicid/reddit")
def reddit_endpoint(query: str):
    return reddit_scraper.search_reddit(query)

@app.get("/api/topicid/google")
def google_endpoint(query: str):
    return google_scraper.search_google(query)

@app.get("/api/topicid/score")
def score_endpoint(query: str):
    return scoring.score_topic(query)

@app.get("/api/topicid/keywords")
def keywords_endpoint(query: str):
    return keywords.cluster_keywords(query)

@app.get("/api/topicid/competitor")
def competitor_endpoint(query: str):
    return competitor.competitor_analysis(query)

@app.get("/api/topicid/templates")
def templates_endpoint(query: str):
    return templates.generate_templates(query)
