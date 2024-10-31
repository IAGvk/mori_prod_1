sp = {
        "business_context" : {
                "businessContext": {
                "persona": "Executive Manager",
                "businessVertical": "Tech & Ops - Partnering, Procurement & Commercial ",
                "winningAspiration": "Become a function that our stakeholders want to work with, using our capabilities to create value today, while leveraging our external perspective to capitalise on the opportunities of tomorrow."
                },
                "focusAreas": [
                { 
                "name": "Procurement and Supplier Management",
                "priorityOutcome": "Lead the way on IAG\u2019s Procurement and Supplier Governance uplift (deliver against APRA survey, CPS230, Audit findings, etc). Optimise our Procurement & Partnering process to make it easier to onboard/manage suppliers. Leverage metrics to demonstrate continuous improvement. Optimise spend through category/portfolio plans in-line with T&O priorities. Nail major contract renewals e.g. Microsoft, PwC, EY, Salesforce.",
                "measurableTarget": "X% increase in PP&C Customer Satisfaction scores X% Reduction in software costs (contract term consolidation / optimisation)",
                "risksAndDependencies": "-External regulatory requirements i.e. CPS230, -PP&C capacity to support high volume of low value activity,  -Internal cost challenges and stretches"
                }
                ]
                },
        "ppt_template_path" : "./utils/mori_template_2.pptx",
"1" : {
        "value_areas" : {
                'Operational Efficiency': {'Description': 'performing current workflows with less cost, more accuracy'},
                'Customer Value': {'Description': 'improving customer experience, customer service, and increasing personalisation'},
                'Competitive Advantage': {'Description': 'new products and services that differentiate from competitors'},
                'Decision Intelligence And Reporting': {'Description': 'support strategic choices with data-driven insights and creation of reporting'},
                'Technology Effectiveness': {'Description': 'accelerating the creation and maintenance of software and IT infrastructure by developing code, test scripts, insights'},
                'Creative Design': {'Description': 'supporting the creation and consistency of visual and creative elements'},
                'Strategic Planning And Risk Management': {'Description': 'enhancing the ability to anticipate and prepare for scenarios and potential risks'},
                'Team Satisfaction And Effectiveness': {'Description': 'team communications, knowledge management, onboarding, training team'}
                }, 
        "get_value_areas" : """
                As an Australia-first strategy planner, your aim is to develop an AI focussed implementation strategy for the following persona : {persona} for the business vertical : {businessVertical}
                Consider the various components of the current strategy as submitted : 
                {business_context}
                
                Identify which of the following value areas can be focussed upon during the implementation of the above startegy : 
                {value_areas}

                Strictly return a json of value areas identified.
                for example: {{"strategy_linked_value_areas" : [ 'CustomerValue', 'DecisionIntelligenceAndReporting', 'CreativeDesign' ] }}
                """,
        "example_opps" : {
                "1": 
                {'value_area': 'Operational Efficiency',
                'opportunities_identified': ['Implement AI-driven predictive maintenance systems to preemptively address IT infrastructure issues, reducing downtime and maintenance costs.',
                'Adopt AI-powered automation to streamline claims processing, enhancing speed and accuracy while reducing operational expenses.']
                },
                "2": 
                {'value_area': 'Strategic Planning And Risk Management',
                'opportunities_identified': ['Develop AI models to forecast market trends and customer behavior, providing actionable insights for strategic planning.',
                'Integrate AI into risk management frameworks to identify and assess potential risks in real-time, enabling proactive mitigation strategies.']
                },
                "3": 
                {'value_area': 'Decision Intelligence And Reporting',
                'opportunities_identified': ['Leverage AI to create dynamic, real-time dashboards that provide insights into engineering team backlogs and productivity metrics.',
                'Use AI-driven analytics to monitor and report on technology adoption, ensuring alignment with governance and strategic objectives.',]
                },
                "4": 
                {'value_area': 'Technology Effectiveness',
                'opportunities_identified': ['Apply AI to automate the review and update of technology controls, ensuring compliance with evolving standards.',
                'Enhance software development and IT operations with AI-powered code analysis and test automation, accelerating delivery and improving quality.']
                }
                },
        "get_opportunities" : """
                As an strategy assistant, your aim is to help develop an AI focussed implementation for persona - {persona} of business vertical - {businessVertical}, in a leading Australian Insurance Group that has multiple departments and teams.
                
                The aim is to identify and work on AI-based opportunities in the identified value_areas as follows: {value_area_with_examples} 
                Examples are provided in each value area, to help you align your AI based opportunities for above persona. 
                
                Generate two opportunity statements on how AI can be utilised to drive value for each of the identified value areas in context of examples collected.
                Use the focus areas and their metrics as a reference for creating opportunities specific to the business context:{businessContext}
                Here's a sample output of opportunity json :
                {example_opps}

                Ensure the output is strictly list of json as shown in sample, with 2 opportunities for each value area.
                """

        },
"2" : {
        "responsible_use_guidelines":{
                "base_need": "Setting the Course – Balancing near term and long term opportunities for AI use in your plan",
                "AI Responsible Use": {
                "Parameters" : { "y-axis" : "Risk & Complexity - As we move from first to last application type, we see an increase in the risk as well as complexity of the application",
                                "x-axis" : "Impact -  As we move from the first to last application type we see an increase in the Impact of the application on the organisation"}, 
                "Application Types": {
                        "Personal Assistants": "ChatGPT or coding assistants like MS Copilot, assisting and providing advice to a worker.",
                        "Content Workers": "Automated document review, draft content generation, multi-media review and translation. Augmenting human work processes",
                        "Customer Service Delivery": "Content generation, directly served to consumer. Chatbots, voice-bots, Q&A bots, email bots.",
                        "Triage, Review & Risk Assessment": "Claims, complaints, fraud triage, case summarisation, underwriting & claim decisions, risk & legal",
                        "End-to-End Decisioning": "End-to-end complaint handling, fraud case handling, claim review and decisioning.",
                        "Connected Knowledge": "Unstructured data and models forming the basis of operations",
                        },
                "Transformation on time and usage basis": {
                        "Horizon 1: FY24-FY26": "Everyday Use - Everyday AI is focused on Individual productivity. It enables workers to do what they already do faster and more efficiently.",
                        "Horizon 2: FY25-27": "Augmentation - Making recommendations or insights on a specific processes, it knows what steps to take next, provides insights but generally follows what we do today.",
                        "Horizon 3: FY26-30": "Transformation - AI First Company. We find completely new business models and ways to operate. It doesn't just make us faster or better. Either it creates new results, or it creates new ways to create new results.",
                        }
                }
        },
        "sample_ai_use_op" : {
        'Strategy': "To responsibly use AI while executing the implementations outlined in the strategy of Executive Manager for 'Integration, API & Services' , we need to consider the applications that can be created based on their position in the Risk & Complexity vs Impact graph and determine their Horizon classification based on timelines and effort for implementation.",
        'applications': [{
            'value_area_name' : "Operational Efficiency",
            'category_name': 'Personal Assistants',
           'riskComplexity': 'Low Risk & Complexity',
           'impact': 'Low Impact',
           'description': 'AI-powered chatbots for internal use to assist employees with integration-related queries. They can provide quick answers to common queries and improve team efficiency for integration workloads.',
            'horizonClassification': 'Horizon 1 (FY24-FY26)',
            'ai_use_class' : 'Everyday Use'
        },        
          {
            'value_area_name' : "Technology Effectiveness",
            'category_name': 'Content Workers',
           'riskComplexity': 'Low to Medium Risk & Complexity',
           'impact': 'Medium Impact',
           'description': 'Automated document review and content generation tools for creating and maintaining API documentation and integration standards. Allows for quicker document creation and automating repetitive tasks which are otherwise ignored by developers leading to knowledge bottlenecks.',
            'horizonClassification': 'Horizon 1 (FY24-FY26)'}],
            'ai_use_class' : 'Everyday Use'
    },
        "get_horizon" :"""
                Taking into account this strategy : 
                {business_context}
                Along with the previously computed AI-led value area discovery and opportunity identification:
                {opp_output}
                Determine how should AI be responsibly used while executing these identified opportunites within these value areas.
                
                Here are some guidelines mapped from a Risk vs Impact graph for understanding a structure of output. 
                {responsible_use_guidelines}

                The two primary aims are :
                1) To identify what kind of applications can be created, for implementing the identified opportunities, based on where they may lie in the Risk & Complexity vs Impact graph
                2) To determine, for each of the suggested type of application, what would be its Horizon classification based on timelines and effort for implementation 

                Here's a sample output json :
                {sample_ai_use_op}

                Strictly return a json in the format as provided in the sample output. Provide top two application suggestions, per value area. Target feasible and easily implementable options first.
                """,
        "info_exposure_vs_sensitivity_rating" : {
                "title": "Risk Rating for Using Specific Type of Information vs How it is Used with AI Application",
                "data": [
                        {
                        "type_of_information": "Public",
                        "prompt_only": 1,
                        "document_upload": 1,
                        "training_tuning": 1
                        },
                        {
                        "type_of_information": "Internal",
                        "prompt_only": 2,
                        "document_upload": 3,
                        "training_tuning": 4
                        },
                        {
                        "type_of_information": "Protected",
                        "prompt_only": 3,
                        "document_upload": 4,
                        "training_tuning": 5
                        },
                        {
                        "type_of_information": "Highly Protected",
                        "prompt_only": 4,
                        "document_upload": 5,
                        "training_tuning": 5
                        }
                ]
                },
        "complexity_of_use_vs_type_of_application" : {
                "title": "Level of Specialisation of Usage vs Type of Application",
                "data": [
                        {
                        "level_of_specialisation": "Individual : General/Expert Human in the Loop",
                        "internal_or_non_material_applications": 1,
                        "external_or_material_insurance_operations": 2
                        },
                        {
                        "level_of_specialisation": "Process Augmentation : Expert in the Loop",
                        "internal_or_non_material_applications": 2,
                        "external_or_material_insurance_operations": 4
                        },
                        {
                        "level_of_specialisation": "Process Intelligence : AI First",
                        "internal_or_non_material_applications": 3,
                        "external_or_material_insurance_operations": 5
                        }
                ]
                },
        "sample_ai_use_op_2" : {
                        'strategy': "To responsibly use AI while executing the implementations outlined in the strategy of Executive Manager for 'Integration, API & Services' , we need to consider the applications that can be created based on their position in the Risk & Complexity vs Impact graph and determine their Horizon classification based on timelines and effort for implementation.",
                        'applications': [{
                                'value_area_name' : "Operational Efficiency",
                                'category_name': 'Content Workers',
                                'riskComplexity': 'Low Risk & Complexity',
                                'impact': 'Medium Impact',
                                'description': 'Automated document review and content generation tools for creating and maintaining API documentation and integration standards.',
                                'horizonClassification': 'Horizon 1 (FY24-FY26)',
                                'ai_use_class' : 'Everyday Use',
                                'risks' : {
                                        "infoExposure": "Document Upload or Training/Tuning tasks",
                                        "infoSensitivity": "Internal",
                                        "level_of_specialisation_interaction": "Process Augmentation with Expert in the Loop",
                                        "app_operation" : "Internal or Non-material Applications",
                                        "riskRating": [2,2],
                                        "reasoning" : "detailed reasoning why this app is rated this risk rating"}
                                },        
                                {
                                'value_area_name' : "Customer Value",
                                'category_name': 'Customer Service Delivery',
                                'riskComplexity': 'Low to Medium Risk & Complexity',
                                'impact': 'Medium Impact',
                                'description': 'Email bot for sending downtime emails and query resolutions to customers around Integration and API services incidents.',
                                'horizonClassification': 'Horizon 1 (FY24-FY26)',
                                'ai_use_class' : 'Everyday Use',
                                'risks' : {
                                        "infoExposure": "Document Upload or Training/Tuning tasks",
                                        "infoSensitivity": "Protected",
                                        "level_of_specialisation_interaction": "Process Intelligence with AI First",
                                        "app_operation" : "External or Material Insurance Operations",
                                        "riskRating": [3,5],
                                        "reasoning" : "reason why this app is rated such"}
                                },
                                {
                                'value_area_name': 'Technology Effectiveness',
                                'category_name': 'End-to-End Decisioning',
                                'riskComplexity': 'High Risk & Complexity',
                                'impact': 'High Impact',
                                'description': 'Incorporate AI into IT service management for predictive incident prioritization in engineering operations.',
                                'horizonClassification': 'Horizon 3 (FY26-30)',
                                'ai_use_class': 'Transformation',
                                'risks': {'infoExposure': 'Training/Tuning',
                                        'infoSensitivity': 'Highly Protected',
                                        'level_of_specialisation_interaction': 'Process Intelligence : AI First',
                                        'app_operation': 'External or Material Insurance Operations',
                                        'riskRating': [5,5],
                                        'reasoning': 'The application uses highly protected information for AI training and is critical to operations, thus it has the highest risk rating.'}
                                }]
                },
        "sample_ai_use_op_2_2" : {
                        'strategy': "To responsibly use AI while executing the implementations outlined in the strategy of Executive Manager for 'Integration, API & Services' , we need to consider the risk rating, info sensitivity, info exposure, level_of_specialisation_interaction, category of app_operationas well the reasoning for this risk, that can be estimated based on their Risk complexity, Impact in the Risk & Complexity vs Impact graph, Horizon classification and app category provided.",
                        'applications': [{
                                'value_area_name' : "Operational Efficiency",
                                'category_name': 'Content Workers',
                                'riskComplexity': 'Low Risk & Complexity',
                                'impact': 'Medium Impact',
                                'description': 'Automated document review and content generation tools for creating and maintaining API documentation and integration standards.',
                                'horizonClassification': 'Horizon 1 (FY24-FY26)',
                                'ai_use_class' : 'Everyday Use',
                                'risks' : {
                                        "infoExposure": "Document Upload or Training/Tuning tasks",
                                        "infoSensitivity": "Internal",
                                        "level_of_specialisation_interaction": "Process Augmentation with Expert in the Loop",
                                        "app_operation" : "Internal or Non-material Applications",
                                        "riskRating": [2,2],
                                        "reasoning" : "detailed reasoning why this app is rated this risk rating"}
                                }]
                },
        "get_risks" : """Consider the following Responsible Use recommendations provided earlier << {ai_use_applications}>>
                Passing them through the following two matrices for :-
                1)Information Exposure vs Sensitivity Rating : <<{info_exposure_vs_sensitivity_rating}>> 
                2)Level of Specialisation-Interaction vs Type of Application-Operations : <<{complexity_of_use_vs_type_of_application}>> 

                Add the relevant Risk rating for both these segments for each of the suggested applications for each value area in the input. 

                Here's a reference sample output json:
                {sample_ai_use_op_2}

                Ensure the output json follows the format provided in the sample output json
                """       
    },
"3" : {        
        "ai_enablment_business_matrix" : {
                "Quadrant 1": {
                        "description": "Enterprise Apps available to all",
                        "strategy": "Deploy First - Shape later if tool unsuitable. This quadrant focuses on deploying already available tools for users across the organisation that are readily deployable with all accesses and governances approved.",
                        "examples": ["General productivity tools", "Collaboration platforms"]
                },
                "Quadrant 2": {
                        "description": "Specialised Apps; ‘Process or Team Copilot’",
                        "strategy": "Identify and implement specialized applications that enhance specific processes or team functions. These tools are tailored to meet the unique needs of different teams or processes.",
                        "examples": ["Team-specific automation tools", "Process optimization applications"]
                },
                "Quadrant 3": {
                        "description": "Virtual Low Code / No Code Agents",
                        "strategy": "Empower users to create and customize their own solutions with minimal coding. Focus on providing platforms that enable rapid development and deployment of virtual agents.",
                        "examples": ["Customizable virtual agents", "Low code development platforms"]
                },
                "Quadrant 4": {
                        "description": "Multi-tenanted specialised Copilot",
                        "strategy": "Develop and deploy industry-specific AI solutions that cater to specialized needs. These solutions are designed to provide expert assistance in niche areas.",
                        "examples": ["Industry-specific AI solutions", "Specialized virtual assistants"]
                }
        },
        "sample_tech_quad_ip_1" : {
                "Strategy": "To responsibly use AI while executing the implementations outlined in the strategy for various value areas, we need to consider the applications based on their Risk & Complexity vs Impact graph and determine their Horizon classification based on timelines and effort for implementation.",
                "applications": [
                        {
                        "category_name": "Content Workers",
                        "riskComplexity": "Low to Medium Risk & Complexity",
                        "impact": "Medium Impact",
                        "description": "AI-powered automation to streamline claims processing and enhance engineering tooling governance.",
                        "value_area_name": "Operational Efficiency",
                        "horizonClassification": "Horizon 1 (FY24-FY26)",
                        "ai_use_class": "Everyday Use",
                        "risks": {
                                "infoExposure": "Document Upload",
                                "infoSensitivity": "Internal",
                                "level_of_specialisation_interaction": "Process Augmentation : Expert in the Loop",
                                "app_operation": "Internal or Non-material Applications",
                                "riskRating": 3,
                                "reasoning": "The application involves internal documents and requires expert oversight, leading to a moderate risk rating."
                        }
                        },
                        {
                        "category_name": "Connected Knowledge",
                        "riskComplexity": "High Risk & Complexity",
                        "impact": "Very High Impact",
                        "description": "Develop AI models to forecast engineering market trends and customer behavior for strategic planning.",
                        "value_area_name": "Strategic Planning And Risk Management",
                        "horizonClassification": "Horizon 3 (FY26-30)",
                        "ai_use_class": "Transformation",
                        "risks": {
                                "infoExposure": "Training/Tuning",
                                "infoSensitivity": "Highly Protected",
                                "level_of_specialisation_interaction": "Process Intelligence : AI First",
                                "app_operation": "External or Material Insurance Operations",
                                "riskRating": 5,
                                "reasoning": "Forecasting market trends involves highly protected information and is transformative in nature, requiring the highest level of risk management."
                        }
                        }
                ]
         },
        "sample_tech_quad_op_1" : {
                "1": {
                "new_app_name": "DocStreamliner",
                "value_area_name": "Operational Efficiency",
                "ai_use_class": "Everyday Use",
                "category_name": "Content Workers",
                "description": "AI-powered automation to streamline claims processing and enhance engineering tooling governance.",
                "ai_enablement_quadrant": "Quadrant 2",
                "quadrant_reasoning": "This application falls into Quadrant 2 as it involves specialized tools for document review and content generation, tailored to enhance specific processes within the procurement and supplier management function."
                },
                "2": {
                "new_app_name": "TrendForecaster",
                "value_area_name": "Strategic Planning And Risk Management",
                "ai_use_class": "Transformation",
                "category_name": "Connected Knowledge",
                "description": "Develop AI models to forecast engineering market trends and customer behavior for strategic planning.",
                "ai_enablement_quadrant": "Quadrant 4",
                "quadrant_reasoning": "This application falls into Quadrant 4 as it involves developing industry-specific AI solutions for forecasting market trends, which requires specialized expertise and caters to niche strategic planning needs."
                }
        },
        "get_quad" : """
                In this final step of our strategy building, we are to decide the Technological Enablement of the suggested AI application, suggesting how the AI applications need to be implemented. 
                Evaluate the following applications and their descriptions against the provided tech enablement matrix and map them to one of the 4 quadrants: 
                Application : <<{application}>>
                Tech Enablement Matrix : <<{ai_enablment_business_matrix}>>

                Here is how the sample input - output should look like: 
                sample input : <<{sample_tech_quad_ip_1}>>
                sample output : <<{sample_tech_quad_op_1}>>

                Strictly follow the json format mentioned in the sample output. 
                """,
        "enablement_route_instructions" : """
                <instructions>
                <implementation_categories>
                        <category>
                        <name>Deploy for Users</name>
                        <description>This category is applicable for applications like chatbots, search engines, report generation, coding copilot. Here we can easily just deploy one of the existing solutions already available.</description>
                        </category>
                        <category>
                        <name>Shape with Activators</name>
                        <description>This category is applicable for applications where direct deployment is not possible, but a bit of augmentation to customise the application would help. Something like Low-Code/NoCode tools.</description>
                        </category>
                        <category>
                        <name>Compose with Builders</name>
                        <description>This category is applicable for highly complex applications that require building from scratch. These would include an inhouse Knowledge Bot, Customer Service Assistant for Insurance, Architecture Governance Assistant and similar solutions.</description>
                        </category>
                </implementation_categories>
                </instructions>
                """,
        "dsb_instructions" : """
                        <instructions>
                        <if_condition>
                                <condition>
                                IAG does not have any Data or IP advantage in the domain of the operation of this application (Large volume of Data or Highly Specialised Knowledge)
                                </condition>
                                <action>
                                Deploy First and Shape later(only if Deployed tool is unsuitable)
                                </action>
                                <examples>
                                <example>MS Copilot</example>
                                <example>Github Copilot</example>
                                <example>Nice CXOne</example>
                                <example>NewRelic AI</example>
                                <example>Appian AI</example>
                                </examples>
                        </if_condition>
                        <if_condition>
                                <condition>
                                IAG has a specific Data Advantage (due to large volume of data available in the domain) or an IP advantage (due to large amount of specialised understanding of the niche) in the domain of the operation of this application
                                </condition>
                                <actions>
                                <check>
                                        <question>Is the data to be used for the application associated with high risk?</question>
                                        <question>Does the application require a high degree of customisation?</question>
                                        <if_either_true>
                                        <action>Compose with Builders model - build the application with the help of the AI CoE</action>
                                        <examples>
                                                <example>CASI</example>
                                                <example>ARKI</example>
                                                <example>AAP on GCP</example>
                                        </examples>
                                        </if_either_true>
                                        <if_neither_true>
                                        <action>Shaping with Activators model - enhance existing applications with an AI layer</action>
                                        <description>Low code and no-code applications would form a part of this segment.</description>
                                        <examples>
                                                <example>LUMI</example>
                                                <example>GENI</example>
                                        </examples>
                                        </if_neither_true>
                                </check>
                                </actions>
                        </if_condition>
                        </instructions>

                        """,
        "list_of_gai" :{
                "Live Uses": {
                        "Microsoft Copilot for web": {
                        "Description": "AI chat solution (think ChatGPT) available as part of IAG Microsoft 365 license",
                        "Usage": "Find out how others are using Copilot for Web here: Copilot for web - Prompt ideas (sharepoint.com)"
                        },
                        "GitHub Copilot": {
                        "Description": "Developer Assistant to write code and solve issues, faster",
                        "Features": [
                                "Suggests individual lines and whole functions instantly",
                                "Powered by a generative AI model developed by GitHub, OpenAI, and Microsoft"
                        ],
                        "Representatives": ["Artika Narayan", "Glen Kennedy"]
                        },
                        "GenAI Claims assistant": {
                        "Description": "Improved employee and customer experience in claims handling",
                        "Functionality": "Claims Agent asks questions and CASI provides answers from relevant Product Disclosure Statements and policy documents",
                        "Scope": "Now extended to Property and Motor Claims",
                        "Representatives": ["Anna Coticchio", "MICHAEL LO1"]
                        },
                        "New Relic AI": {
                        "Description": "Observability Assistant",
                        "Purpose": "Designed to help every team member improve observability, not just engineers",
                        "Integration": "Combines OpenAI's large language models (LLMs) with unified telemetry data platform",
                        "Representatives": ["Lee McRae", "Shefali Varma", "Anuj Kumar"]
                        },
                        "Appian" : "The Appian AI Process Platform includes everything you need to design, automate, and optimize even the most complex processes, from start to finish.", 
                        "NICE CX ONE" : {
                        "description": "Designed to exponentially boost overall customer experience performance.",
                        "integration": "Combines the company’s CXone, Copilot, Autopilot, and Actions tools in a CX-aware AI platform.",
                        "functions": [
                                "Advanced augmentation",
                                "Effortless skill transfer between humans and AI",
                                "Inserting contextual insights at key moments throughout the customer journey"
                                ],
                        "benefits": "Users benefit from AI-leveraging capabilities, allowing for contextual insights during the customer journey."
                        }
                },
                "Other Pilots": {
                        "Copilot for M365": {
                        "Description": "Gen AI within the Microsoft apps",
                        "Details": "Embedded in Microsoft 365 apps such as Teams, Outlook, Word & PowerPoint, connected to Microsoft data",
                        "Status": "Early Adopter Program with 300 Early Adopters currently using the tool",
                        "Representatives": ["Daniel Egan", "Duane Herring"]
                        },
                        "Generative AI Agent Builder - LUMI": {
                        "Description": "Build safe, reusable GAI agents, anchored in our data to automate tasks",
                        "Applications": [
                                "Content centre script creation",
                                "Marketing content creation",
                                "Customer response editing"
                        ],
                        "Resources": "Check out or add your use case here - LUMI Use Cases - Strategy & Innovation - Analytics - Confluence (atlassian.net)",
                        "Representatives": ["Ehsan Mazloumi", "Omid Karr"]
                        },
                        "Gemini": {
                        "Description": "Generative AI Assistant across Google Cloud Platform",
                        "Purpose": "Increase productivity and efficiency in data engineering, data analysis, and platform security and operations workflows",
                        "Technology": "Powered by generative AI models from Google",
                        "Representatives": ["Burak Hoban", "Omid Karr"]
                        },
                        "Knowledge Assist": {
                        "Description": "Improve the quality and search & retrieval of knowledge articles",
                        "Purpose": "Increase productivity and efficiency in service and claims knowledge by quickly accessing and improving the quality of knowledge articles",
                        "Representatives": ["Omid Karr", "Ehsan Mazloumi"]
                        },
                        "ARKI ArchAssist": {
                        "Description": "Improve the quality and efficiency of developing IT artefacts and assessments",
                        "Usage": "Used to create draft artefacts for IT Assessments and understanding",
                        "Representative": "Kirit Kundu"
                        }
                }
        },
        "sample_tech_en_op_2" : {
                        "app_name": "TeamAssistant",
                        "value_area_name": "Team Success and Effectiveness",
                        "ai_use_class": "Everyday Use",
                        "enablement_route": "Deploy for Users",
                        "potential_app_reuse": ["Microsoft Copilot for Web", "Github Copilot"],
                        "data_advantage" : "low",
                        "ip_advantage" : "low"
                },
        "get_route" : """
                In this final step of our strategy building, we are to decide the Technological Enablement Route of the suggested AI application. 
                enablement_route_instructions :- 
                {enablement_route_instructions}
                
                Consider the below questions and answers provided by persona : {persona} for an AI recommended application implementation :-
                {application}
                
                Here are some guiding instructions :-
                {dsb_instructions}
                
                Also, take reference of these solutions that are currently available in the organisation, while mapping. 
                You should suggest which Enablement route can be suggested and which applications can be probably reused, from the deployable solutions in this list.
                {list_of_gai}
                
                Here's a sample output format: 
                <<{sample_tech_en_op_2}>>

                Ensure the output is valid json and only has keys mentioned in the sample output. Reverify your json before returning output.
                """ 
        },
"4" : {
    "get_format_prompt" : """Take into account the following instructions : {special_instruction}
                Evaluate the available input <<{previous_output}>> against the sample output format <<{expected_sample_op}>>.
                1) Ensure all keys in the expected output dictionary are present in the input. 
                If absent, add the key and the relevant value for the same in the final output returned.
                2) Ensure no extra keys are present in the input, except for the ones required in the expected output dictionary.
                If present, remove the unnecessary keys and only keep the relevant keys in the final output dictionary. 
                3) If there is no mismatch of keys, ensure that the formatting of the json is correct and a valid json is available at the output. 
                4) If input is in the expected output format, with no keys mismatch and no json formating errors, then return the input json as the output json, with no change. 
                """
        }
}