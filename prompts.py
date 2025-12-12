def email_prompt(user_query, tone): 
    prompt = f"""
            You are a customer support executive.
            Write a reply email for the following customer message.
            Create:
            1. Subject line
            2. Summary of the issue in one line
            3. Full email reply in concise and short way 

            Tone: {tone} 
            Customer message: 
            \"\"\"{user_query}\"\"\"
            """ 
    return prompt  

    # prompt = f"""
    #         You are an expert customer support executive.
    #         Generate the following:
    #         1. A short subject line
    #         2. A one-line summary of the customer issue
    #         3. A full reply email.

    #         Tone: {tone}
    #         Customer message:
    #         \"\"\"{user_query}\"\"\"
    #         """
    # return prompt 
