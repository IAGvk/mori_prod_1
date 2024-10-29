from time import time
from langchain.prompts import PromptTemplate
import json
import os

from typing import Dict

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from azure.identity import AzureDeveloperCliCredential
from azure.core.exceptions import ClientAuthenticationError
from azure.core.credentials import AccessToken

from langchain_community.callbacks import get_openai_callback
from langchain_openai import AzureChatOpenAI
from pydantic import HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict

# ============= models ========================

class AzureDeploymentConfig(BaseSettings):
    model_config = SettingsConfigDict(env_prefix='vk_') #SettingsConfigDict(env_prefix='ka_')  # such that you can overwrite these values with environment                                                         
    azure_endpoint: HttpUrl = "https://payg-kar-d-r1-oai.openai.azure.com"
    deployment_name: str = "default-gpt4-turbo"
    openai_api_version: str = "2024-02-01"
    token_scope: str = "https://cognitiveservices.azure.com/.default"


# =============== model initialisation with azure dev backend refresh token ===========

def get_token():
    config = AzureDeploymentConfig()
    credential = DefaultAzureCredential(exclude_interactive_browser_credential=False)
    token = credential.get_token(config.token_scope)
    return token
    
# Function to refresh the token if needed
def refresh_token_if_needed(token: AccessToken):
    if token.expires_on - time() < 300:  # Refresh if less than 5 minutes left
        token = get_token()
    return token.token


def initialize_gpt_models(temperature: float = 0.0, top_p: float = 0.5):
    config = AzureDeploymentConfig()
    token = get_token()
    # token_provider = get_bearer_token_provider(
    #     DefaultAzureCredential(exclude_interactive_browser_credential=False),config.token_scope
    # )
    main_model = AzureChatOpenAI(
        azure_endpoint=str(config.azure_endpoint),
        deployment_name=config.deployment_name,
        openai_api_version=config.openai_api_version,
        # azure_ad_token_provider=token_provider,
        azure_ad_token_provider=lambda: refresh_token_if_needed(token),
        temperature=temperature,
        top_p=top_p,
        model_kwargs={"response_format": {"type": "json_object"}}
    )

    json_model = AzureChatOpenAI(
        azure_endpoint=str(config.azure_endpoint),
        deployment_name=config.deployment_name,
        openai_api_version=config.openai_api_version,
        # azure_ad_token_provider=token_provider,
        azure_ad_token_provider=lambda: refresh_token_if_needed(token),
        temperature=temperature,
        top_p=top_p,
        model_kwargs={"response_format": {"type": "json_object"}}
    )
    return main_model, json_model

# =========================================================


# modify validate_json_model 
def validate_json_gpt_model(prompt, json_model):
    if not is_json_gpt(prompt):
        response = json_model.invoke([ ("system",
                                        "Validate the given json string and correct it wherever required to convert it into a valid JSON structure."),
                                        ("human", prompt),
                                     ])
        resp = response.content
        # validated_json_dict = json.loads(resp)
        return resp

    return prompt
    
def is_json_gpt(response_output):
    try:
        json.loads(response_output)
        return True
    except json.JSONDecodeError:
        print("GPT main_model failed to provide valid json.")
        return False

# ============ model outputs ===================

# modify get_gemini_response
def get_gpt_model_response(prompt, main_model, json_model):
    raw = main_model.invoke(prompt)
    raw_text = raw.content
    raw_text_validated = validate_json_gpt_model(raw_text, json_model)
    try:
        raw_json = json.loads(raw_text_validated)
        return raw_json
    except Exception as e:
        print("The json_model failed to return valid json for ", raw_text[:100], ". . .")
        return raw_text