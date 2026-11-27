source("analysis_preamble.R")

nExps <- 6

#READ DATA OF TARGET SIZES
targetSizes <- read.csv(paste(csvDir, "target_sizes.csv", sep="")) %>%
   dplyr::as_tibble(.) %>%
   #dplyr::filter(., experiment %in% expsToAnalyze) %>%
   dplyr::mutate(., experiment = as.character(experiment),
                                   subject = as.character(subject),
                                 degSize = targetSize/30)

#LOAD THE DATA THAT WAS USED IN THE EXPERIMENTS
experimentNames <- c("expCont1", "expCont2", "expStats1",
                     "expStats2", "expCrowding", "expCrowdingSupp2")
allPerfs <- list()
filteredPerfs <- list()

for (exp in c(1:nExps)) {
  expName <- experimentNames[exp]
  expPerf <- readRDS(paste(dataSummaryDir, expName, ".Rda", sep=""))
  #save data from all subjects in expPerf
  expPerf <- dplyr::group_by(expPerf, subject, targetImage, n) %>%
    dplyr::summarize(., meanPerf = mean(success), maxPerf = max(success)) %>%
    ungroup(.) %>%
    dplyr::mutate(., experiment = as.character(exp))
  allPerfs <- rbind(allPerfs, expPerf)
  #save data from unfiltered subjects in filteredPerfs
  if (filterSubjects) {
    if (!is.na(asymmThreshold)) {
      filterList <- readRDS(paste(dataSummaryDir,
                                  "asymmetric_subjects.Rda", sep="")) %>%
          dplyr::filter(., experiment == as.character(exp))
      } else {
        filterList <- NA
      }
    expPerf <- filter_subjects(expPerf, performanceThreshold, sizeThreshold,
                               removeFirstAuthor, filterList)
  }
  filteredPerfs <- rbind(filteredPerfs, expPerf)
}

#COMPUTE SOME DEMOGRAPHICS AND OTHER NUMBERS TO PUT IN THE TEXT
#how many participations each subject had
participationCount <- dplyr::select(allPerfs, experiment, targetImage, subject) %>%
  unique(.) %>%
  dplyr::group_by(., subject) %>%
  dplyr::summarize(., participations = n()) %>%
  dplyr::ungroup(.)

genderCount <- dplyr::select(targetSizes, experiment, subject, gender) %>%
  unique(.) %>%
  dplyr::group_by(., gender) %>%
  dplyr::summarize(., genderC = n()) %>%
  dplyr::ungroup(.)

subjectCountF <- dplyr::select(filteredPerfs, experiment, targetImage, subject) %>%
  unique(.) %>%
  dplyr::group_by(., subject) %>%
  dplyr::summarize(., participations = n()) %>%
  dplyr::ungroup(.)

totalSubjects <- length(unique(allPerfs$subject))
femaleN <- with(genderCount, genderC[gender=="F"])
totalTextureSessions <- nrow(allPerfs)
filteredTextureSessions <- nrow(filteredPerfs)
nDiscardedTS <- totalTextureSessions - filteredTextureSessions

#Count how many subjects were included in each experiment 
allSubjectCount <- dplyr::select(allPerfs, experiment, subject) %>%
  unique(.) %>%
  dplyr::group_by(., experiment) %>%
  dplyr::summarize(., allSubjects = n()) %>%
  dplyr::ungroup(.)
includedSubjectCount <- dplyr::select(filteredPerfs, experiment, subject) %>%
  unique(.) %>%
  dplyr::group_by(., experiment) %>%
  dplyr::summarize(., usedSubjects = n()) %>%
  dplyr::ungroup(.)
#Count used subjects in supplementary
includedSubjectCountSupp <- dplyr::filter(filteredPerfs, targetImage == "T1" |
                                      (targetImage == "T2" & experiment == "4" &
                                       n == 90)) %>%
  dplyr::select(., experiment, subject) %>%
  unique(.) %>%
  dplyr::group_by(., experiment) %>%
  dplyr::summarize(., usedSubjectsSupp = n()) %>%
  dplyr::ungroup(.)

experimentSubjectCount <- merge(allSubjectCount, includedSubjectCount,
                                by = c("experiment")) %>%
  merge(includedSubjectCountSupp, by = c("experiment"))

#Count how many sessions were used in each experiment 
allSessionCount <- dplyr::select(allPerfs, experiment, subject, targetImage) %>%
  unique(.) %>%
  dplyr::group_by(., experiment) %>%
  dplyr::summarize(., allSessions = n()) %>%
  dplyr::ungroup(.)
includedSessionCount <- dplyr::select(filteredPerfs, experiment, subject,
                                  targetImage) %>%
  unique(.) %>%
  dplyr::group_by(., experiment) %>%
  dplyr::summarize(., usedSessions = n()) %>%
  dplyr::ungroup(.)
experimentSessionCount <- merge(allSessionCount, includedSessionCount,
                                by = c("experiment"))

#get the min and max N of trials for each experiment
nTrials <- dplyr::select(allPerfs, experiment, n) %>%
  unique(.) %>%
  dplyr::group_by(., experiment) %>%
  dplyr::summarize(., minN = min(n), maxN = max(n)) %>%
  dplyr::ungroup(.)

