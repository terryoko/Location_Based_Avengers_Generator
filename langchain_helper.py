#LOAD LIBRARIES
import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableSequence
from langchain_openai import ChatOpenAI
import api_key

os.environ["OPENAI_API_KEY"] = api_key.OPENROUTER_API_KEY
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"

model = ChatOpenAI(model="openai/gpt-4o-mini")


#Validate if location is a valid location
def location_validator(location):
    check_prompt = ChatPromptTemplate.from_messages([
        ("system", "You're a strict validator"),
        ("human",
            f"Is {location} a real geographical location (city, state, country)?"
            "Answer only with a plain 'yes' or 'no', no trailing of leading .")
    ])

    msg = (check_prompt | model).invoke({"location": location})
    answer = str(msg.content).strip().lower()

    return answer == "yes"

def gen_movie_name_and_cast(location):
    #Validates the location entry to see if it is valid first
    if not location_validator(location):
        return {
            "error": f"{location} is not a recognized real-world location."}

    #chain 1 : movie title
    movie_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a creative movie title generator who is precise and gives a straightfoward answer."),
        ("human", "Give me a name for an Avengers movie based in {Location}.")
    ])

    movie_chain = RunnableSequence(movie_prompt | model)
    movie_msg = movie_chain.invoke({"Location": location})
    movie = movie_msg.content

    #chain 2: cast
    cast_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a creative movie cast director who is precise, funky, straight to the point and the best in the industry."),
        ("human",
         "Give me names of 10 known actors and actresses from {Location} that would be a great cast for {movie}, "
         "the character they will play, and one short reason why they fit. "
         "Format EXACTLY! like this: 1. Actor/Actress - Character - Why")
    ])

    cast_chain = RunnableSequence(cast_prompt | model)
    cast_msg = cast_chain.invoke({"Location": location, "movie": movie})


    print("Movie:", movie)
    print("Cast:", cast_msg.content)

    return{
        "location": location,
        "movie": movie,
        "cast": cast_msg.content
    }

if __name__ == "__main__":
    print(gen_movie_name_and_cast("Kaduna, Nigeria"))
