# Get SerpApi search results
# flow is flow object that references tool name with .output to get output
results = flow["Search Google Patents via SerpApi 2"].output
patents = results.get("organic_results", [])

if patents and len(patents) > 0:
    # Match found - collect evidence
    evidence_list = []
    for i, patent in enumerate(patents[:3], 1):
        evidence_list.append(
            f"{i}. {patent.get('title', 'N/A')} "
            f"({patent.get('publication_number', 'N/A')}) - "
            f"{patent.get('abstract', 'N/A')[:100]}..."
        )
    
    evidence = "\n".join(evidence_list)
    
    #user uploaded patent found stored in evidence as string out of all patents available we get the match
    self.output.value = f"""Match Found: YES Evidence:{evidence} Total patents found: {len(patents)}"""
    
else:
    #else there is no matching patent found in patent search
    self.output.value="""Match Found: NO Evidence: No prior art found matching the search criteria."""