def process_logs(file_path):
  
    level_counts = {}
    service_counts = {}
    error_samples = []

    with open(file_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = [p.strip() for p in line.split("|")]
            if len(parts) != 4:
                continue
            ts, level, service, msg = parts
            # Count levels
            level_counts[level] = level_counts.get(level, 0) + 1
            # Count services
            service_counts[service] = service_counts.get(service, 0) + 1
            # Keep first 5 ERROR samples
            if level == "ERROR" and len(error_samples) < 5:
                error_samples.append(line)
    
    return level_counts, service_counts, error_samples
