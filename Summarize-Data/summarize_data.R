source("./analysis_preamble.R")

# Variables by which to build of each experiment, index = experiment number
#check they must have the same list names as the data files names
summaryVar <- list(
  expCont1 = c("targetImage", "TFdistance", "fillRing"),
  expCont2 = c("targetImage", "surroundShape"),
  expCont2supp = c("targetImage", "TFdistance", "surroundShape"),
  expStats1 = c("targetImage", "TFdistance", "surroundImage"),
  expStats1supp = c("TFdistance", "surroundImage"),
  expStats2 = c("targetImage", "surroundType"),
  expStats2supp = c("targetImage", "TFdistance", "surroundType"),
  expCrowding = c("targetImage", "flankerPosition"),
  expCrowdingSupp = c("targetImage", "TFdistance", "flankerPosition"),
  expCrowdingSupp2 = c("targetImage", "TFdistance", "flankerPosition"))

### automatic
fixedVar <- c("subject", "correctQuadrant", "subjectQuadrant")

files <- list.files(csvDir)
dataSummary <- list()
quadrantSummary <- list()
controlPerformance <- list()
targetSizes <- read.csv(paste(csvDir, "target_sizes.csv", sep=""))
targetSizes$n <- NA
targetSizes$success <- NA
targetSizes$sd <- NA
targetSizes <- as_tibble(targetSizes)

dataFiles <- dir(csvDir)

for (exp in 1:length(summaryVar)) {
  expName <- names(summaryVar)[exp]
  keeperCols <- c(summaryVar[[exp]], fixedVar)
  expData <- read.csv(paste(csvDir, expName, ".csv", sep="")) %>%
    dplyr::select(., keeperCols) %>%
    mutate(., outcome = as.integer(correctQuadrant==subjectQuadrant),
           subject=factor(subject)) %>%
    group_by(., subject)

  # Change NaNs for "C" of control and convert to factors
  expSummary <- expData #summary temp
  expVar <- summaryVar[[expName]]
  for (n in 1:length(expVar)) {
    varName <- expVar[n]
    expSummary[[varName]] <- as.factor(expSummary[[varName]])
    varLabels <- levels(expSummary[[varName]])
    varLabels[varLabels=="NaN"] <- "C"
    levels(expSummary[[varName]]) <- varLabels
    expSummary <- group_by_(expSummary, varName, add=TRUE)
  }

  # summarise and ungroup summary
  expSummary <- dplyr::summarise(expSummary, 
    n=length(subject), 
    Ncorrect=sum(outcome),
    Nwrong = n-Ncorrect,
    success=mean(outcome),
    sd=sqrt(success*(1-success)/n)) %>%
    ungroup(.)

  # save as Rda
  summaryFileName <- paste(dataSummaryDir, expName, ".Rda", sep="") 
  saveRDS(expSummary, file = summaryFileName)

  # Add control performance to the target sizes in the experiments
  if (expName %in% c("expCrowdingSupp2", "expStats1supp", "expStats2supp")) {
    expCtrlPerf <- expSummary %>%
      dplyr::filter(., TFdistance=="C") 
  } else if (expName == "expCont1"){ #one subject didn't have control
    expCtrlPerf <- expSummary %>%
      dplyr::filter(., TFdistance=="C") 
    missingSubject <- levels(expCtrlPerf$subject)[!(levels(expCtrlPerf$subject)
                              %in% expCtrlPerf$subject)]
    newRow <- list(missingSubject, "T1", "C", "No", NA, NA, NA, NA, NA) 
    expCtrlPerf <- rbind(expCtrlPerf, newRow)
  } else if (expName == "expCont2supp"){
    expCtrlPerf <- expSummary %>%
      dplyr::filter(., TFdistance=="C" & surroundShape=="ring") 
  }

  if (expName %in% c("expCont1", "expCont2supp", "expStats1supp",
                     "expStats2supp", "expCrowdingSupp")) {
    expInds <- which(targetSizes$experiment == exp)
    expTargetSizes <- dplyr::filter(targetSizes, experiment==exp)

    # Get indexes to rearrange expCtrlPerf to same order as expTargetSizes
    rearrangeIndex <- match(expTargetSizes$subject, expCtrlPerf$subject)

    expCtrlPerf <- expCtrlPerf[rearrangeIndex,]
    targetSizes$n[expInds] <- expCtrlPerf$n
    targetSizes$success[expInds] <- expCtrlPerf$success
    targetSizes$sd[expInds] <- expCtrlPerf$sd
  }
}

controlPerformance <- targetSizes

controlPerfFilename <- paste(dataSummaryDir, "control_performance.Rda",sep="") 
saveRDS(controlPerformance, file = controlPerfFilename)

### Modify some aspects of the summary .Rda files

# Experiment 1
fileName <- paste(dataSummaryDir, "expCont1.Rda", sep="")
expSummary <- readRDS(fileName)
indexC <- expSummary$TFdistance=="C"
expSummary$fillRing <- as.character(expSummary$fillRing)
expSummary$fillRing[indexC] <- "C"
expSummary$fillRing <- as.factor(expSummary$fillRing)
saveRDS(expSummary, fileName)

