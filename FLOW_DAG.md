# Scene Processing Flow DAG

```mermaid
flowchart TD
    Start["start<br/>(@card)<br/>Initialize data loader"]
    
    CheckNew["check_for_new_scenes<br/>Scan Azure & update cache"]
    
    ShouldDownload{"should_download_or_exit<br/>(condition)"}
    
    ShouldEnd["should_end<br/>(no work)"]
    
    Start1["should_download"]
    
    ForEach1["download_data (foreach)"]
    Process1["process_data"]
    
    ForEach2["download_data (foreach)"]
    Process2["process_data"]
    
    Aggregate["aggregate_data<br/>(join)"]
    
    Split["split_processing<br/>(split)"]
    
    Stats["generate_statistics"]
    Dataset["prepare_output_dataset"]
    
    Join["join_results<br/>(join)"]
    
    End["end<br/>Finalize"]
    
    Start --> CheckNew
    CheckNew --> ShouldDownload
    
    ShouldDownload -->|has scenes| Start1
    ShouldDownload -->|no scenes| ShouldEnd
    ShouldEnd --> End
    
    Start1 --> ForEach1
    Start1 --> ForEach2
    
    ForEach1 --> Process1
    ForEach2 --> Process2
    
    Process1 --> Aggregate
    Process2 --> Aggregate
    
    Aggregate --> Split
    
    Split --> Stats
    Split --> Dataset
    
    Stats --> Join
    Dataset --> Join
    
    Join --> End
    
    style Start fill:#e1f5e1
    style End fill:#f5e1e1
    style ShouldDownload fill:#e1e5f5
    style Aggregate fill:#f5e1e5
    style Split fill:#e5e1f5
    style Join fill:#e5e1f5
    style ForEach1 fill:#fff5e1
    style ForEach2 fill:#fff5e1
    style Process1 fill:#fff5e1
    style Process2 fill:#fff5e1
```

## Flow Description

### Sequential Steps
1. **start**: Initialize Azure data loader and cache
2. **check_for_new_scenes**: Scan Azure storage for scene files, compare MD5 hashes with cache
3. **should_download_or_exit**: Conditional step - proceed if there are new/modified scenes, otherwise exit
4. **should_download**: Setup for foreach processing (only reached if scenes exist)

### Parallel Processing (Foreach)
5. **download_data**: Download scene, CAD, and trajectory data for each scene (runs in parallel)
6. **process_data**: Process and validate downloaded data (runs in parallel)

### Join & Split
7. **aggregate_data**: Join all parallel downloads into single list
8. **split_processing**: Split into two branches for parallel execution

### Parallel Processing (Split)
9. **generate_statistics**: Calculate statistics on all scenes
10. **prepare_output_dataset**: Package datasets for output

### Final Join & End
11. **join_results**: Join statistics and dataset results
12. **end**: Finalize and cleanup

## Key Features
- **Conditional Logic**: Early exit if no new scenes
- **Parallel Downloads**: Multiple scenes downloaded concurrently
- **Join-Split Pattern**: Aggregate → Process in Parallel → Join
- **State Management**: Cache tracks processed vs new/modified scenes

