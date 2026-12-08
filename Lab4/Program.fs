open System

// 1. Один и тот же алгоритм: параметры кортежем и в каррированном виде.
let tupleFunction (a, b) = (a + b, a * b)
let curriedFunction a b = (a + b, a * b)

// 2–3. Рекурсивная сумма диапазона и ее хвосторекурсивный вариант.
let rec rangeSum fromValue toValue =
    if fromValue > toValue then 0
    else fromValue + rangeSum (fromValue + 1) toValue

let rangeSumTail fromValue toValue =
    let rec loop current acc =
        if current > toValue then acc
        else loop (current + 1) (acc + current)
    loop fromValue 0

// 4. Конечный автомат с тремя состояниями, заданный взаимной рекурсией.
type MachineState =
    | Ready
    | Working
    | Paused

let runMachine events =
    let rec ready input =
        match input with
        | [] -> [ Ready ]
        | "start" :: rest -> Ready :: working rest
        | _ :: rest -> Ready :: ready rest
    and working input =
        match input with
        | [] -> [ Working ]
        | "pause" :: rest -> Working :: paused rest
        | "reset" :: rest -> Working :: ready rest
        | _ :: rest -> Working :: working rest
    and paused input =
        match input with
        | [] -> [ Paused ]
        | "resume" :: rest -> Paused :: working rest
        | "reset" :: rest -> Paused :: ready rest
        | _ :: rest -> Paused :: paused rest
    ready events

// 5. Суммирование трех чисел: лямбда получает либо кортеж, либо 3 аргумента.
let applyTupleSum (a, b, c) operation = operation (a, b, c)
let applyCurriedSum a b c operation = operation a b c

// 6. Обобщенный кортеж и вариант с конкретными типами, выведенными из тела.
let makeTuple a b c = (a, b, c)
let makeIntFloatString a b c = (a + 0, b + 0.0, c + "")

// 7. Двухэтапное создание обобщенной функции: сначала операция, затем аргументы.
let makeThreeArgumentAdder combine =
    fun a b c -> combine (combine a b) c

let addThreeInt = makeThreeArgumentAdder ((+): int -> int -> int)
let addThreeFloat = makeThreeArgumentAdder ((+): float -> float -> float)
let addThreeString = makeThreeArgumentAdder ((+): string -> string -> string)

// 8. List comprehension.
let evenTriples =
    [ for value in [ 1 .. 10 ] do
          if value % 2 = 0 then
              yield (value, value * value, value * value * value) ]

// 9. Квадраты списка через Head/Tail: if и сопоставление на уровне функции.
let rec squaresIf values =
    if List.isEmpty values then []
    else values.Head * values.Head :: squaresIf values.Tail

let rec squaresPattern = function
    | [] -> []
    | head :: tail -> head * head :: squaresPattern tail

// 10–12. Три комбинации функций обработки списков.
let source = [ 1; 2; 3; 4; 5; 6 ]

// Комбинация 1 завершается агрегированием.
let combinationAggregate values =
    values
    |> List.map (fun x -> x * 2)
    |> List.sortDescending
    |> List.filter (fun x -> x > 4)
    |> List.sum

// Комбинация 2 повторяет действия первой и завершается fold.
let combinationFold values =
    values
    |> List.map (fun x -> x * 2)
    |> List.sortDescending
    |> List.filter (fun x -> x > 4)
    |> List.fold (+) 0

// Комбинация 3 завершается zip.
let combinationZip values =
    values
    |> List.map (fun x -> x * 2)
    |> List.sortDescending
    |> List.filter (fun x -> x > 4)
    |> List.zip [ "a"; "b"; "c"; "d" ]

// Те же операции, записанные через композицию функций >>.
let mapDouble = List.map (fun x -> x * 2)
let sortDescending = List.sortDescending
let filterGreaterThanFour = List.filter (fun x -> x > 4)
let aggregateWithSum = List.sum
let foldWithSum = List.fold (+) 0
let zipWithLabels = List.zip [ "a"; "b"; "c"; "d" ]

let composedAggregate = mapDouble >> sortDescending >> filterGreaterThanFour >> aggregateWithSum
let composedFold = mapDouble >> sortDescending >> filterGreaterThanFour >> foldWithSum
let composedZip = mapDouble >> sortDescending >> filterGreaterThanFour >> zipWithLabels

let printResult title value =
    printfn "%s: %A" title value

[<EntryPoint>]
let main _ =
    printfn "Лабораторная работа №4: функции и обработка данных в F#"
    printResult "Кортежная функция (3, 4)" (tupleFunction (3, 4))
    printResult "Каррированная функция 3 4" (curriedFunction 3 4)
    printResult "Обычная рекурсия: сумма [1..5]" (rangeSum 1 5)
    printResult "Хвостовая рекурсия: сумма [1..5]" (rangeSumTail 1 5)

    let events = [ "start"; "pause"; "resume"; "reset"; "start" ]
    printResult "События автомата" events
    printResult "Трасса автомата" (runMachine events)

    printResult "Лямбда с кортежем" (applyTupleSum (2, 3, 4) (fun (a, b, c) -> a + b + c))
    printResult "Лямбда в каррированном виде" (applyCurriedSum 2 3 4 (fun a b c -> a + b + c))
    printResult "Обобщенный кортеж" (makeTuple "x" 2 true)
    printResult "Типизированный кортеж int/float/string" (makeIntFloatString 7 2.5 "F#")

    printResult "Сложение трех int" (addThreeInt 1 2 3)
    printResult "Сложение трех float" (addThreeFloat 1.5 2.0 3.5)
    printResult "Сложение трех string" (addThreeString "F" "#" "!")
    printResult "Кортежи четных элементов (значение, квадрат, куб)" evenTriples
    printResult "Квадраты (if + Head/Tail)" (squaresIf [ 1; 2; 3; 4 ])
    printResult "Квадраты (pattern matching)" (squaresPattern [ 1; 2; 3; 4 ])

    let aggregateResult = combinationAggregate source
    let foldResult = combinationFold source
    printResult "Комбинация map/sort/filter/sum" aggregateResult
    printResult "Та же комбинация с fold" foldResult
    printResult "Комбинация map/sort/filter/zip" (combinationZip source)
    printResult "Композиция >>, агрегирование" (composedAggregate source)
    printResult "Композиция >>, fold" (composedFold source)
    printResult "Композиция >>, zip" (composedZip source)
    printfn "Проверка равенства sum и fold: %b" (aggregateResult = foldResult)
    0
