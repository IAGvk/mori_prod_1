import io
import os
import json
from typing import Dict, Tuple
from fastapi import FastAPI, HTTPException, Query, Header
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, validator
from typing import List, Dict, Union, Optional
from pptx import Presentation
from utils.signup import generate_next_id, create_user_folders, save_users
from ppt import create_slide
import utils.fe_utils as fut
import utils.segment_outputs as so
import utils.segment_prompts as sp

sp = sp.sp

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this to your React app's URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ContentValueType = Union[str, List[str], List[Dict[str, Union[str, int]]]]
ContentValueType = Union[str, List[str], List[List[Union[str, int]]], List[Dict[str, Union[str, int]]]]

class ContentItem(BaseModel):
    type: str
    value: Optional[ContentValueType] = None
    data: Optional[ContentValueType] = None
    headers: Optional[List[str]] = None
    graphType: str = None

class SlideData(BaseModel):
    title: str
    content: List[ContentItem]

class PresentationData(BaseModel):
    slides: List[SlideData]

class UserLogin(BaseModel):
    email: str
    password: str

def ensure_directory(path):
    os.makedirs(path, exist_ok=True)

# Function 1: Save data to a JSON file
def save_to_json(path: str, filename: str, data: dict):
    full_path = os.path.join(path, filename)
    try:
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, 'w') as file:
            json.dump(data, file, indent=2)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving file: {str(e)}")

# Function 2: Read data from a JSON file
def read_from_json(path: str, filename: str) -> Tuple[Dict, int, str]:
    full_path = os.path.join(path, filename)
    try:
        with open(full_path, 'r') as file:
            return json.load(file), 200, ""
    except FileNotFoundError:
        return {}, 404, "File not found"
    except json.JSONDecodeError:
        return {}, 400, "Invalid JSON file"
    except Exception as e:
        return {}, 500, f"Error reading file: {str(e)}"

def filter_slides(slides, selected_cards):
    if not selected_cards:
        return {"slides": slides}

    filtered_slides = []

    for slide in slides:
        filtered_content = []
        for content in slide["content"]:
            filtered_data = [
                row for row in content["data"]
                if row[0] in selected_cards
            ]

            if filtered_data:
                filtered_content.append({
                    "headers": content["headers"],
                    "data": filtered_data,
                    "type": content["type"]
                })

        if filtered_content:
            filtered_slides.append({
                "title": slide["title"],
                "content": filtered_content
            })

    return {"slides": filtered_slides}

def user_exists(user_id):
    users, status_code, error_message = read_from_json("./jsons/users/", "users.json")
    if status_code != 200:
        if status_code == 404:
            raise HTTPException(status_code=500, detail="Users file not found")
        elif status_code == 400:
            raise HTTPException(status_code=500, detail="Invalid users file")
        else:
            raise HTTPException(status_code=500, detail=error_message)

    for user in users:
        if user.get('id') == user_id:
            return {"message": "Login successful", "data": user_id}

    return None

def convert_ai_use_json_list(input_list):
    converted_list = []
    
    for input_json in input_list:
        # Extract risks dictionary for easier access
        risks = input_json.get('risks', {})
        
        converted_json = {
            "name": input_json.get('value_area_name'),
            "applicationTypes": input_json.get('category_name'),
            "horizon": input_json.get('ai_use_class')+ " " +input_json.get('horizonClassification'),
            "infoExposure": risks.get('infoExposure'),
            "dataSensitivity": risks.get('infoSensitivity'),
            "complexityOfUsage": input_json.get('riskComplexity'),
            "riskRating": risks.get('riskRating'),
            "description":input_json.get('description'),
            "reasoning": [risks.get('reasoning')] if risks.get('reasoning') else [],
            "level_of_specialisation_interactionact":risks.get('level_of_specialisation_interaction'),
            "app_operation":risks.get('app_operation'),
        }
        
        converted_list.append(converted_json)
    return converted_list

def extract_applications(data):
    applications = []
    id_counter = 1  # Initialize the counter
    print(data, "+"*80)
    for key, value in data.items():  # Changed from item() to items() to fix syntax
        for application in value:
            application['id'] = id_counter  # Add the incremental id
            applications.append(application)  # Use append instead of extend
            id_counter += 1  # Increment the counter for the next application

    return applications

# Pydantic model for request body
class DataModel(BaseModel):
    data: dict

class UserLoginData(BaseModel):
    email: str
    password: str
class UserLogin(BaseModel):
    data: UserLoginData

class DataModelList(BaseModel):
    data: list

class GeneratePPTRequest(BaseModel):
    type: str  
    selected_cards: List[dict] 

@app.post("/save-business-context")
async def save_business_context(data: DataModel, User_id: str = Header(...)):
    user_check_result = user_exists(User_id)
    if user_check_result is None:
        raise HTTPException(status_code=403, detail="User not found")

    save_to_json(f"./jsons/{User_id}/input/", "business_context.json", data.data)

    va = so.get_seg1_p1_value_areas(data.data)
    save_to_json(f"./jsons/{User_id}/gpt_output/", "suggested_va.json", va)

    s_template, s_status, s_err = read_from_json(f"./jsons/{User_id}/output/", "suggestion_output_template.json")

    s_out_new = so.filter_suggestion_output(va, s_template) 
    save_to_json(f"./jsons/{User_id}/output/", "suggestion_output.json", s_out_new)

    suggestion_output, status_code, error_message = read_from_json(f"./jsons/{User_id}/output/", "suggestion_output.json")
    if status_code != 200:
        raise HTTPException(status_code=status_code, detail=error_message)
    return suggestion_output

@app.post("/save-suggestions")
async def save_suggestions(data: DataModel, User_id: str = Header(...)):
    user_check_result = user_exists(User_id)
    if user_check_result is None:
        raise HTTPException(status_code=403, detail="User not found")
    save_to_json(f"./jsons/{User_id}/input/", "suggestion_input.json", data.data)


    business_context = so.load_business_context(User_id)
    
    suggestions_json, suggestions_json_status_code, suggestions_json_error_message = read_from_json(f"./jsons/{User_id}/input/", "suggestion_input.json")
    value_area_with_examples = so.filter_suggestion_input(suggestions_json)

    opps = so.get_opportunities_gpt(business_context, value_area_with_examples) 
    save_to_json(f"./jsons/{User_id}/gpt_output/", "opportunities.json", opps)

    opps_list = fut.convert_json_to_opps_list(opps)
    save_to_json(f"./jsons/{User_id}/output/", "opportunities.json", opps_list)

    opportunities, opp_status, opp_error = read_from_json(f"./jsons/{User_id}/output/", "opportunities.json")

    if opp_status != 200:
        raise HTTPException(status_code=opp_status, detail=opp_error)

    return opportunities

@app.get("/fetch-ai-strategy")
async def fetch_ai_strategy(User_id: str = Header(...)):
    user_check_result = user_exists(User_id)
    if user_check_result is None:
        raise HTTPException(status_code=403, detail="User not found")

    business_context = so.load_business_context(User_id)
    opps, opps_status, opps_error = read_from_json(f"./jsons/{User_id}/gpt_output/", "opportunities.json")

    ai_apps = so.get_ai_applications(business_context, opps)
    save_to_json(f"./jsons/{User_id}/gpt_output/", "ai_strategy_output.json", ai_apps)

    flatten_ai_apps = fut.extract_and_flatten_strategy_op(ai_apps)
    save_to_json(f"./jsons/{User_id}/gpt_output/", "flattened_ai_strategy_output.json", flatten_ai_apps)

    application_list1 = [v for k, v in flatten_ai_apps.items()]
    
    save_to_json(f"./jsons/{User_id}/output/", "ai_application_list.json", application_list1)

    application_list = extract_applications(ai_apps)
    return application_list

@app.post("/save-ai-strategy")
async def save_ai_strategy(data: DataModelList, User_id: str = Header(...)):
    user_check_result = user_exists(User_id)
    if user_check_result is None:
        raise HTTPException(status_code=403, detail="User not found")
    # selected applications saved into ai_strategy_input > prompt > ai_use
    save_to_json(f"./jsons/{User_id}/input/", "ai_strategy_input.json", data.data)
    ai_use, ai_status, ai_error = read_from_json(f"./jsons/{User_id}/output/", "ai_use.json")
    if ai_status != 200:
        raise HTTPException(status_code=ai_status, detail=error_message)
    return ai_use

@app.get("/fetch-ai-use")
async def fetch_ai_use(User_id: str = Header(...)):
    user_check_result = user_exists(User_id)
    if user_check_result is None:
        raise HTTPException(status_code=403, detail="User not found")
    #save ai_use json to ./jsons/{User_id}/output/","ai_use_gpt_output.json"
    
    business_context = so.load_business_context(User_id)
    selected_ai_apps, selected_ai_apps_status, selected_ai_apps_error = read_from_json(f"./jsons/{User_id}/input/", "ai_strategy_input.json")
    apps_json = fut.convert_apps_list_json(selected_ai_apps)
    # print(apps_json)
    print("="*80)
    
    save_to_json(f"./jsons/{User_id}/output/", "ordered_apps.json", apps_json)
    # add id key here 

    raw_ai_use, ai_use_json, ai_use_list, ordered_apps = so.get_ai_use(business_context, apps_json)
    save_to_json(f"./jsons/{User_id}/gpt_output/", "raw_ai_use.json", raw_ai_use)
    save_to_json(f"./jsons/{User_id}/gpt_output/", "ai_use.json", ai_use_json)
    save_to_json(f"./jsons/{User_id}/output/", "ai_use_list.json", ai_use_list)
    save_to_json(f"./jsons/{User_id}/output/", "ordered_apps_post_ai_use.json", ordered_apps)

    # ai_use, ai_status, ai_error = read_from_json(f"./jsons/{User_id}/output/","ai_use_gpt_output.json")
    # result = fut.convert_ai_use_json_list(ai_use["applications"])

    return ai_use_list

@app.get("/fetch-tech-reasoning")
async def fetch_tech_reasoning(User_id: str = Header(...)):
    user_check_result = user_exists(User_id)
    if user_check_result is None:
        raise HTTPException(status_code=403, detail="User not found")

    ai_use_json, status, error = read_from_json(f"./jsons/{User_id}/gpt_output/", "ai_use.json")
    
    # get op on quad 
    tech_quad = so.get_tech_quadrant(ai_use_json)
    save_to_json(f"./jsons/{User_id}/gpt_output/", "tech_quad_raw.json", tech_quad)

    tech_quad_dict = fut.nested_dict_to_dict(tech_quad) 
    save_to_json(f"./jsons/{User_id}/output/", "tech_quad_dict.json",tech_quad_dict)

    input_data, input_code, input_message = read_from_json(f"./jsons/{User_id}/output/", "tech_quad_dict.json")
    question_data, question_code, question_message = read_from_json(f"./jsons/{User_id}/output/", "tech_quad_question.json")
    if input_code != 200:
        raise HTTPException(status_code=input_code, detail=input_message)
    if question_code != 200:
        raise HTTPException(status_code=question_code, detail=question_message)


    transformed_data = fut.transform_tech_reasoning_json(User_id, input_data, question_data)
    save_to_json(f"./jsons/{User_id}/output/", "tech_enablement_values.json", transformed_data)

    return transformed_data


@app.post("/save-tech-reasoning")
async def save_tech_reasoning(data: DataModel, User_id: str = Header(...)):
    user_check_result = user_exists(User_id)
    if user_check_result is None:
        raise HTTPException(status_code=403, detail="User not found")

    save_to_json(f"./jsons/{User_id}/input/", "tech_reasoning.json", data.data)
    tech_reasoning, status_code, error_message = read_from_json(f"./jsons/{User_id}/input/", "tech_reasoning.json")
    
    final_result = so.get_enablement_route(tech_reasoning)
    save_to_json(f"./jsons/{User_id}/gpt_output/", "final_result.json", final_result)
    # convert final_result to result
    result_output = fut.convert_final_result(final_result)
    save_to_json(f"./jsons/{User_id}/output/", "converted_final_result.json", result_output)
    
    # result_output, status_code, error_message = read_from_json(f"./jsons/{User_id}/output/", "result.json")
    result_output, status_code, error_message = read_from_json(f"./jsons/{User_id}/output/", "converted_final_result.json")

    if status_code != 200:
        raise HTTPException(status_code=status_code, detail=error_message)
    return result_output

@app.post("/generate-ppt")
async def generate_ppt(request: GeneratePPTRequest, User_id: str = Header(...)):
    user_check_result = user_exists(User_id)
    if user_check_result is None:
        raise HTTPException(status_code=403, detail="User not found")

    if request.type.lower() not in ["short", "comprehensive"]:
        raise HTTPException(status_code=400, detail="Invalid type. Use 'short' or 'comprehensive'.")
    
    json_file = "short_table.json" if request.type == "short" else "table.json"
    filename = "short_presentation.pptx" if request.type == "short" else "presentation.pptx"
    json_data, status_code, error_message = read_from_json(f"./jsons/{User_id}/output/", json_file)

    save_to_json(f"./jsons/{User_id}/input/", "final_selected_result.json", request.selected_cards)

    # json_file = "final_result.json" if request.type == "short" else "table.json"
    # filename = "MORI_tool_recommendations.pptx" if request.type == "short" else "presentation.pptx"
    new_data, status_code, error_message = read_from_json(f"./jsons/{User_id}/gpt_output/", "final_result.json")

    # # Filter slides
    # filtered_json_data = filter_slides(json_data.get("slides", []), request.selected_cards)

    if status_code != 200:
        raise HTTPException(status_code=status_code, detail=error_message)
    
    try:
        presentation_data = PresentationData(**json_data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON structure: {str(e)}")

    # prs = Presentation()
    # for slide_data in presentation_data.slides:
    #     create_slide(prs, slide_data)

    ppt_template = sp["ppt_template_path"]
    prs = Presentation(ppt_template)
    prs = fut.create_the_ppt(prs, new_data)
    ppt_io = io.BytesIO()
    prs.save(ppt_io)
    ppt_io.seek(0)

    return StreamingResponse(
        ppt_io,
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

@app.post("/login")
def login(data: UserLogin):
    users, status_code, error_message = read_from_json("./jsons/users/", "users.json")
    if status_code != 200:
        raise HTTPException(status_code=status_code, detail=error_message)
    for u in users:
        if u['email'] == data.data.email and u['password'] == data.data.password:
            user_details = u.copy()
            del user_details['password']
            return {"message": "Login successful", "data": user_details}
    raise HTTPException(status_code=400, detail="Invalid email or password")

@app.post("/signup")
async def signup(data: DataModel):
    users, status_code, error_message = read_from_json("./jsons/users/", "users.json")
    
    if any(existing_user['email'] == data.data["email"] for existing_user in users):
        raise HTTPException(status_code=400, detail="User with this email already exists")
    
    if any(existing_user['name'] == data.data["name"] for existing_user in users):
        raise HTTPException(status_code=400, detail="Username already taken")
    
    existing_ids = [u['id'] for u in users]
    new_user_id = generate_next_id(existing_ids)
    
    new_user = {
        "id": new_user_id,
        "name": data.data["name"],
        "email": data.data["email"],
        "password": data.data["password"]  # Note: In production, hash the password!
    }
    
    users.append(new_user)
    # save_users(users)
    save_to_json(f"./jsons/users/", "users.json", users)
    
    create_user_folders(new_user_id)
    
    return {"message": "User created successfully", "data": {"id":new_user["id"], "name":new_user["name"], "email":new_user["email"]}}

@app.get("/")
async def read_root():
    return {"message": "Welcome to the FastAPI application!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)